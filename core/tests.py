import io
import importlib
import json
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import polib
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.template import Context, Template
from django.test import RequestFactory, SimpleTestCase, TestCase
from django.urls import reverse
from django.utils.translation import override

from .models import ArchiveDocument, EnsembleMember, HistoryReference
from .article_presentation import split_byline


class ArticleBylineTests(SimpleTestCase):
    def test_legacy_bylines_in_three_languages_and_multiple_authors(self):
        cases = [
            ('Б.Джумадилов «Во Франции»', '«Во Франции»', 'Б.Джумадилов'),
            ('Б. Жұмаділов. Францияда', 'Францияда', 'Б. Жұмаділов'),
            ('B. Dzhumadilov. In France', 'In France', 'B. Dzhumadilov'),
            ('Нуржанова Ш., Кожахметова Р. «Дос-Мукасан»: в чем феномен?', '«Дос-Мукасан»: в чем феномен?', 'Нуржанова Ш., Кожахметова Р.'),
            ('Sh. Nurzhanova and R. Kozhakhmetova. A phenomenon', 'A phenomenon', 'Sh. Nurzhanova and R. Kozhakhmetova'),
            ('Sulu Baidabekkyzy. The Dos-Mukasan Phenomenon', 'The Dos-Mukasan Phenomenon', 'Sulu Baidabekkyzy'),
        ]
        for title, display_title, author in cases:
            with self.subTest(title=title):
                self.assertEqual(split_byline(title), (display_title, author))

    def test_does_not_treat_an_interview_subject_or_publication_as_author(self):
        title = 'Ш. Омаров: «Источником вдохновения была народная музыка»'
        self.assertEqual(split_byline(title), (title, ''))
        with override('ru'):
            doc = ArchiveDocument(title=title, source='Казахстанская правда')
            self.assertEqual(doc.display_author, '')
            self.assertEqual(doc.title, title)
            doc.author = 'Редактор'
            self.assertEqual(doc.display_author, 'Редактор')


class ArticleReaderTests(TestCase):
    def setUp(self):
        self.doc = ArchiveDocument.objects.create(
            title_ru='Б.Джумадилов «Во Франции»',
            title_kk='Б. Жұмаділов. Францияда',
            title_en='B. Dzhumadilov. In France',
            description_ru='Уникальный русский текст.',
            description_kk='Қазақ тіліндегі толық мәтін.',
            description_en='The complete English text.',
            source_ru='Название газеты', doc_type='newspaper', year=1985,
            file='documents/example.pdf',
        )

    def test_listing_only_shows_title_and_author_and_reader_loads_localized_body(self):
        for lang, heading, title, author, body in [
            ('ru', 'Электронный архив', '«Во Франции»', 'Б.Джумадилов', self.doc.description_ru),
            ('kk', 'Электрондық мұрағат', 'Францияда', 'Б. Жұмаділов', self.doc.description_kk),
            ('en', 'Electronic Archive', 'In France', 'B. Dzhumadilov', self.doc.description_en),
        ]:
            with self.subTest(lang=lang), override(lang):
                listing = self.client.get(reverse('core:archive'))
                self.assertContains(listing, f'class="arch-hero__title">{heading}</h1>')
                self.assertContains(listing, title)
                self.assertContains(listing, author)
                self.assertNotContains(listing, body)
                self.assertNotContains(listing, 'Читать полностью')
                self.assertNotContains(listing, 'Название газеты')
                self.assertContains(listing, 'class="arch-card__preview"')
                reader = self.client.get(reverse('core:archive_detail', args=[self.doc.pk]), {'reader': '1'})
                self.assertContains(reader, body)
                self.assertContains(reader, '/media/documents/example.pdf')
                self.assertNotContains(reader, '<html')
                detail = self.client.get(reverse('core:archive_detail', args=[self.doc.pk]))
                self.assertContains(detail, body)
                self.assertContains(detail, heading)
                self.assertNotContains(detail, 'reader=1')

    def test_filters_compose_and_search_finds_explicit_authors(self):
        ArchiveDocument.objects.create(title_ru='Другой материал', year=1970)
        self.doc.author_ru = 'Уникальный Автор'
        self.doc.save()
        with override('ru'):
            response = self.client.get(reverse('core:archive'), {
                'period': '1980-1989', 'type': 'newspaper', 'q': 'Уникальный Автор', 'sort': 'old',
            }, HTTP_HX_REQUEST='true')
            self.assertEqual([doc.pk for doc in response.context['documents']], [self.doc.pk])
            self.assertNotContains(response, '<html')
            self.assertIn('HX-Request', response.headers['Vary'])
            invalid = self.client.get(reverse('core:archive'), {'year': 'bad', 'to': '99999999999'})
            self.assertEqual(invalid.status_code, 200)
            self.assertEqual(len(invalid.context['documents']), 2)

    def test_selected_year_takes_precedence_and_empty_filters_are_clear(self):
        with override('ru'):
            response = self.client.get(reverse('core:archive'), {'period': '1967-1969', 'selected_year': '1985'})
            self.assertEqual(len(response.context['documents']), 1)
            self.assertEqual(response.context['active_period'], '')
            empty = self.client.get(reverse('core:archive'), {'q': 'несуществующее название'})
            self.assertContains(empty, 'Попробуйте другое название или измените фильтры.')
            self.assertNotContains(empty, '/mukasan-panel/core/archivedocument/add/')

    def test_missing_reader_is_404_and_original_fields_are_unchanged(self):
        with override('ru'):
            self.assertEqual(self.client.get(reverse('core:archive_detail', args=[99999]), {'reader': '1'}).status_code, 404)
            self.client.get(reverse('core:archive'))
            self.doc.refresh_from_db()
            self.assertEqual(self.doc.title_ru, 'Б.Джумадилов «Во Франции»')
            self.assertEqual(self.doc.description_ru, 'Уникальный русский текст.')


class ArchiveSourceCleanupTests(TestCase):
    def test_migration_removes_old_site_from_readers_and_preserves_publications(self):
        document = ArchiveDocument.objects.create(
            title_ru='Заголовок', author_ru='Д. Сулеев',
            description_ru='Полный текст статьи.\n\n[ссылка:http://dos-mukasan.kz/?p=214]',
            description_kk='Мақала мәтіні.\n\n[ссылка:https://www.dos-mukasan.kz/?p=214]',
            description_en='Complete article.\r\n\r\n[ссылка:http://dos-mukasan.kz/?p=214]\r\n',
            source_ru='Архив dos-mukasan.kz', source_kk='dos-mukasan.kz мұрағаты',
            source_en='dos-mukasan.kz archive',
        )
        newspaper = ArchiveDocument.objects.create(
            title_ru='Газетная статья', author_ru='Другой автор', year=1985,
            source_ru='Казахстанская правда',
            description_ru='Текст с источником.\n\n[ссылка:https://example.org/article]',
        )
        migration = importlib.import_module('core.migrations.0019_remove_old_site_mentions')
        apps = MigrationExecutor(connection).loader.project_state(('core', '0018_history_references')).apps
        for _ in range(2):
            migration.clean_archive(apps, SimpleNamespace(connection=connection))
        historical = apps.get_model('core', 'ArchiveDocument').objects.get(pk=document.pk)
        for field in migration.FIELDS:
            self.assertNotIn('dos-mukasan.kz', getattr(historical, field) or '')
        self.assertEqual(historical.author_ru, 'Д. Сулеев')
        for lang, body in [('ru', 'Полный текст статьи.'), ('kk', 'Мақала мәтіні.'), ('en', 'Complete article.')]:
            with self.subTest(lang=lang), override(lang):
                for params in ({}, {'reader': '1'}):
                    response = self.client.get(reverse('core:archive_detail', args=[document.pk]), params)
                    self.assertContains(response, body)
                    self.assertNotContains(response, 'dos-mukasan.kz')
        newspaper.refresh_from_db()
        self.assertEqual(newspaper.source_ru, 'Казахстанская правда')
        self.assertEqual(newspaper.author_ru, 'Другой автор')
        self.assertEqual(newspaper.year, 1985)
        self.assertEqual(newspaper.description_ru, 'Текст с источником.\n\n[ссылка:https://example.org/article]')

    def test_bibliographic_line_keeps_author_title_and_year(self):
        migration = importlib.import_module('core.migrations.0019_remove_old_site_mentions')
        self.assertEqual(
            migration.remove_old_site_mentions('A. Alishbaeva. Seven Young Men and One Young Woman // Архив dos-mukasan.kz. 2010'),
            'A. Alishbaeva. Seven Young Men and One Young Woman. 2010',
        )


class ArchiveAuthorSearchTests(TestCase):
    def setUp(self):
        self.doc = ArchiveDocument.objects.create(
            title_ru='Память о музыке', title_kk='Музыка туралы', title_en='Music memories',
            author_ru='Б. Джумадилов', author_kk='Б. Жұмаділов', author_en='B. Dzhumadilov',
            doc_type='newspaper', year=1985,
        )
        ArchiveDocument.objects.create(title_ru='Другой материал', year=1970)

    def test_author_search_ignores_case_and_initial_spacing_in_all_languages(self):
        for lang, queries in (
            ('ru', ('джумадилов', 'ДЖУМАДИЛОВ', 'б.Джумадилов', 'Б. Джумадилов')),
            ('kk', ('жұмаділов', 'ЖҰМАДІЛОВ', 'б.жұмаділов')),
            ('en', ('dzhumadilov', 'B.DZHUMADILOV')),
        ):
            for query in queries:
                with self.subTest(lang=lang, query=query), override(lang):
                    response = self.client.get(reverse('core:archive'), {'q': query})
                    self.assertEqual([doc.pk for doc in response.context['documents']], [self.doc.pk])

    def test_search_finds_legacy_bylines_and_source_authors(self):
        self.doc.author_ru = ''
        self.doc.title_ru = 'Б.Джумадилов «Во Франции»'
        self.doc.save()
        source_doc = ArchiveDocument.objects.create(title_ru='Воспоминания', source_ru='Улукпан СЫДЫКОВ')
        with override('ru'):
            for query, expected in (('б. Джумадилов', self.doc.pk), ('Сыдыков', source_doc.pk)):
                with self.subTest(query=query):
                    response = self.client.get(reverse('core:archive'), {'q': query}, HTTP_HX_REQUEST='true')
                    self.assertEqual([doc.pk for doc in response.context['documents']], [expected])

    def test_author_search_uses_translations_and_preserves_filters(self):
        ArchiveDocument.objects.create(title_ru='Ранний материал', author_ru='Б. Джумадилов', year=1970)
        with override('en'):
            response = self.client.get(reverse('core:archive'), {
                'q': 'джумадилов', 'period': '1980-1989', 'type': 'newspaper', 'sort': 'old',
            }, HTTP_HX_REQUEST='true')
            self.assertEqual([doc.pk for doc in response.context['documents']], [self.doc.pk])
            self.assertNotContains(response, '<html')

    def test_autocomplete_finds_authors(self):
        with override('ru'):
            response = self.client.get(reverse('core:archive_autocomplete'), {'q': 'джумадилов'})
            self.assertEqual([doc['id'] for doc in response.json()], [self.doc.pk])
            self.assertEqual(self.client.get(reverse('core:archive_autocomplete'), {'q': ' '}).json(), [])

    def test_search_only_checks_titles_and_authors_and_keeps_input_literal(self):
        self.doc.description_ru = 'Редкий рассказ о гастролях'
        self.doc.source_ru = 'Музыка (1985)'
        self.doc.save()
        with override('ru'):
            for query in ('память', 'ПАМЯТЬ О МУЗЫКЕ'):
                with self.subTest(query=query):
                    response = self.client.get(reverse('core:archive'), {'q': query})
                    self.assertEqual([doc.pk for doc in response.context['documents']], [self.doc.pk])
            for query in ('.*', '[', 'несуществующий автор', 'РЕДКИЙ РАССКАЗ', 'музыка (1985)'):
                with self.subTest(query=query):
                    response = self.client.get(reverse('core:archive'), {'q': query})
                    self.assertEqual(list(response.context['documents']), [])

    def test_suleev_query_excludes_mentions_and_other_authors(self):
        suleev = ArchiveDocument.objects.create(title_ru='Д.Сулеев «Все было здорово»', year=1973)
        ArchiveDocument.objects.create(
            title_ru='Интервью с Д.Сулеевым', author_ru='Л. Герций',
            description_ru='Д.Сулеев вспоминает ансамбль.', source_ru='Беседа с Д.Сулеевым', year=2000,
        )
        with override('ru'):
            for query in ('Д.Сулеев', 'д. сулеев', 'СУЛЕЕВ'):
                with self.subTest(query=query):
                    response = self.client.get(reverse('core:archive'), {'q': query})
                    self.assertEqual([doc.pk for doc in response.context['documents']], [suleev.pk])
                    autocomplete = self.client.get(reverse('core:archive_autocomplete'), {'q': query})
                    self.assertEqual([doc['id'] for doc in autocomplete.json()], [suleev.pk])
            filtered = self.client.get(reverse('core:archive'), {'q': 'Сулеев', 'selected_year': '2000'})
            self.assertEqual(list(filtered.context['documents']), [])


class HistoryReferenceTests(TestCase):
    def test_inline_citations_share_numbers_with_sources_and_follow_reordering(self):
        first = ArchiveDocument.objects.create(legacy_source_id=1414, title_ru='Первый источник')
        second = ArchiveDocument.objects.create(legacy_source_id=1461, title_ru='Второй источник')
        first_ref = HistoryReference.objects.create(chapter='history_prehistory', document=first, order=0)
        HistoryReference.objects.create(chapter='history_prehistory', document=second, order=1)
        template = Template('{% load history_sources %}{% history_cite 1461 %}{% history_sources %}')
        for expected_number in (2, 1):
            request = RequestFactory().get('/')
            request.resolver_match = SimpleNamespace(url_name='history_prehistory')
            with override('ru'), self.assertNumQueries(1):
                html = template.render(Context({'request': request}))
            self.assertIn(f'aria-label="Источник {expected_number}: Второй источник">{expected_number}</a>', html)
            row = html.split(f'<li value="{expected_number}">', 1)[1].split('</li>', 1)[0]
            self.assertIn(reverse('core:archive_detail', args=[second.pk]), row)
            first_ref.order = 2
            first_ref.save()

    def test_translated_inline_citations_render_inside_paragraphs(self):
        doc = ArchiveDocument.objects.create(
            legacy_source_id=214, title_ru='Русский источник', title_kk='Қазақша дерек', title_en='English source',
        )
        HistoryReference.objects.create(chapter='history_birth', document=doc)
        for lang, title in (('ru', 'Русский источник'), ('kk', 'Қазақша дерек'), ('en', 'English source')):
            with self.subTest(lang=lang), override(lang):
                response = self.client.get(reverse('core:history_birth'))
                html = response.content.decode()
                article = html.split('<article class="hist-article">', 1)[1].split('</article>', 1)[0]
                self.assertIn('<sup class="hist-citation">', article)
                self.assertIn(f'title="{title}"', article)
                self.assertIn(reverse('core:archive_detail', args=[doc.pk]), article)
                self.assertNotIn('%(ref_', html)
                self.assertNotIn('{{ ref_', html)

    def test_citations_stay_within_section_and_escape_document_titles(self):
        doc = ArchiveDocument.objects.create(legacy_source_id=823, title_ru='<script>alert("x")</script>')
        HistoryReference.objects.create(chapter='history_anniversaries', section='10', document=doc)
        request = RequestFactory().get('/')
        request.resolver_match = SimpleNamespace(url_name='history_anniversaries')
        context = Context({'request': request})
        with override('ru'):
            html = Template('{% load history_sources %}{% history_cite 823 section="10" %}').render(context)
            self.assertIn('hist-citation', html)
            self.assertIn('&lt;script&gt;', html)
            self.assertNotIn('<script>', html)
            missing = Template('{% load history_sources %}{% history_cite 823 999 section="20" %}').render(context)
            self.assertEqual(missing, '')

    def test_sources_link_to_local_archive_in_the_right_chapter_and_anniversary(self):
        doc = ArchiveDocument.objects.create(title_ru='Нужный источник', title_kk='Қажетті дерек', title_en='Relevant source')
        unrelated = ArchiveDocument.objects.create(title_ru='Чужой источник')
        HistoryReference.objects.create(chapter='history_prehistory', document=doc)
        HistoryReference.objects.create(chapter='history_birth', document=unrelated)
        HistoryReference.objects.create(chapter='history_anniversaries', section='10', document=doc)
        for lang in ('ru', 'kk', 'en'):
            with self.subTest(lang=lang), override(lang):
                response = self.client.get(reverse('core:history_prehistory'))
                self.assertContains(response, reverse('core:archive_detail', args=[doc.pk]))
                self.assertNotContains(response, reverse('core:archive_detail', args=[unrelated.pk]))
                anniversary = self.client.get(reverse('core:history_anniversaries')).content.decode()
                panel = anniversary.split('id="anniv-p-10"', 1)[1].split('id="anniv-p-20"', 1)[0]
                self.assertIn(reverse('core:archive_detail', args=[doc.pk]), panel)

    def test_import_preserves_existing_articles_and_is_repeatable(self):
        existing = ArchiveDocument.objects.create(title_ru='Существующая статья', description_ru='Редакторский текст')
        manifest = {
            'documents': [
                {'source_id': 101, 'match_title_ru': 'Существующая статья'},
                {'source_id': 102, 'fields': {'title_ru': 'Новая статья', 'author_ru': 'М. Молдабеков'}},
            ],
            'references': [
                {'chapter': 'history_birth', 'source_id': pid, 'source_url': f'http://dos-mukasan.kz/?p={pid}'}
                for pid in (101, 102)
            ],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'manifest.json'
            path.write_text(json.dumps(manifest), encoding='utf-8')
            call_command('import_history_sources', manifest=path, stdout=io.StringIO())
            new = ArchiveDocument.objects.get(legacy_source_id=102)
            new.description_ru = 'Дополнение редактора'
            new.save()
            call_command('import_history_sources', manifest=path, stdout=io.StringIO())
        existing.refresh_from_db()
        new.refresh_from_db()
        self.assertEqual(ArchiveDocument.objects.count(), 2)
        self.assertEqual(HistoryReference.objects.count(), 2)
        self.assertEqual(existing.description_ru, 'Редакторский текст')
        self.assertEqual(new.description_ru, 'Дополнение редактора')

    def test_import_rolls_back_if_an_existing_source_cannot_be_resolved(self):
        manifest = {'documents': [
            {'source_id': 101, 'fields': {'title_ru': 'Новая статья'}},
            {'source_id': 102, 'match_title_ru': 'Отсутствующая статья'},
        ], 'references': []}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'manifest.json'
            path.write_text(json.dumps(manifest), encoding='utf-8')
            with self.assertRaises(CommandError):
                call_command('import_history_sources', manifest=path, stdout=io.StringIO())
        self.assertEqual(ArchiveDocument.objects.count(), 0)


class ElectronicArchiveTests(TestCase):
    def test_navigation_and_titles_use_electronic_archive_in_every_language(self):
        ArchiveDocument.objects.create(title_ru='Материал', doc_type='article', year=1971)
        for lang, label in [('ru', 'Электронный архив'), ('kk', 'Электрондық мұрағат'), ('en', 'Electronic Archive')]:
            with self.subTest(lang=lang), override(lang):
                response = self.client.get(reverse('core:archive'))
                self.assertContains(response, f'<title>{label} · ')
                self.assertContains(response, f'>{label}</a>', count=2)
                self.assertNotContains(response, '%(period)s')

    def test_book_type_is_no_longer_offered(self):
        self.assertNotIn('book', dict(ArchiveDocument.TYPES))
        with override('ru'):
            response = self.client.get(reverse('core:archive'))
            self.assertNotContains(response, 'value="book"')


class MemberTranslationImportTests(TestCase):
    def test_missing_translations_are_filled_without_overwriting_existing_text(self):
        member = EnsembleMember.objects.create(
            name_ru='ДАРИГА ТУРСЫНОВА', name_en='Editor spelling',
            role_ru='солистка', bio_full_ru='Original biography',
        )
        call_command('complete_member_translations', stdout=io.StringIO())
        member.refresh_from_db()
        self.assertEqual(member.name_en, 'Editor spelling')
        self.assertEqual(member.bio_full_ru, 'Original biography')
        self.assertTrue(member.bio_full_kk)
        self.assertTrue(member.bio_full_en)
        call_command('complete_member_translations', stdout=io.StringIO())
        member.refresh_from_db()
        self.assertEqual(member.name_en, 'Editor spelling')


class HistoryLanguageTests(TestCase):
    def test_history_body_and_navigation_switch_languages(self):
        expectations = {
            'ru': ('Студенческий вокально-инструментальный', 'Предыстория ансамбля'),
            'kk': ('Студенттердің «Дос-Мұқасан»', 'Ансамбльдің алғышарттары'),
            'en': ('The student vocal and instrumental ensemble', 'Before the ensemble'),
        }
        for lang, (body, chapter) in expectations.items():
            with self.subTest(lang=lang), override(lang):
                response = self.client.get(reverse('core:history_idols'))
                self.assertContains(response, body)
                self.assertContains(response, chapter)
                self.assertContains(response, f'lang="{lang}"')
                self.assertContains(response, reverse('core:history_prehistory'))
                if lang != 'ru':
                    self.assertNotContains(response, 'Студенческий вокально-инструментальный')

    def test_all_history_pages_render_in_all_languages(self):
        templates = (Path(settings.BASE_DIR) / 'core/templates/core').glob('history*.html')
        for template in templates:
            for lang in ('ru', 'kk', 'en'):
                with self.subTest(page=template.stem, lang=lang), override(lang):
                    response = self.client.get(reverse(f'core:{template.stem}'))
                    self.assertEqual(response.status_code, 200)
                    self.assertContains(response, f'lang="{lang}"')

    def test_recompiling_catalogues_preserves_full_chapter_translations(self):
        import create_locale

        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            for lang in ('kk', 'en'):
                folder = base / 'locale' / lang / 'LC_MESSAGES'
                folder.mkdir(parents=True)
                original = Path(settings.BASE_DIR) / 'locale' / lang / 'LC_MESSAGES/django.po'
                (folder / 'django.po').write_bytes(original.read_bytes())
                before = {entry.msgid: entry.msgstr for entry in polib.pofile(str(original))}
                with patch.object(create_locale, 'BASE_DIR', base), patch('builtins.print'):
                    create_locale.create_po(lang, create_locale.TRANSLATIONS[lang])
                after = {entry.msgid: entry.msgstr for entry in polib.pofile(str(folder / 'django.po'))}
                self.assertEqual(before, after)

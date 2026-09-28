import io
import tempfile
from pathlib import Path
from unittest.mock import patch

import polib
from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase, TestCase
from django.urls import reverse
from django.utils.translation import override

from .models import ArchiveDocument, EnsembleMember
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
            ('ru', 'Статьи', '«Во Франции»', 'Б.Джумадилов', self.doc.description_ru),
            ('kk', 'Мақалалар', 'Францияда', 'Б. Жұмаділов', self.doc.description_kk),
            ('en', 'Articles', 'In France', 'B. Dzhumadilov', self.doc.description_en),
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


class ArchiveBookImportTests(TestCase):
    def test_import_is_idempotent_and_preserves_editor_changes(self):
        call_command('import_archive_books', stdout=io.StringIO())
        self.assertEqual(ArchiveDocument.objects.filter(doc_type='book').count(), 2)
        book = ArchiveDocument.objects.filter(doc_type='book').first()
        ArchiveDocument.objects.filter(pk=book.pk).update(description_en='Editor revision')
        call_command('import_archive_books', stdout=io.StringIO())
        self.assertEqual(ArchiveDocument.objects.filter(doc_type='book').count(), 2)
        book.refresh_from_db()
        self.assertEqual(book.description_en, 'Editor revision')

    def test_book_filter_and_download_links_work_in_every_language(self):
        call_command('import_archive_books', stdout=io.StringIO())
        ArchiveDocument.objects.create(title_ru='Other article', doc_type='article')
        for lang, label in [('ru', 'Книга'), ('kk', 'Кітап'), ('en', 'Book')]:
            with self.subTest(lang=lang), override(lang):
                response = self.client.get(reverse('core:archive'), {'type': 'book'})
                self.assertContains(response, label)
                self.assertEqual(len(response.context['documents']), 2)
                self.assertNotContains(response, '%(period)s')
                for book in ArchiveDocument.objects.filter(doc_type='book'):
                    detail = self.client.get(reverse('core:archive_detail', args=[book.pk]))
                    self.assertContains(detail, book.file.url)
                    self.assertContains(detail, getattr(book, f'title_{lang}'))
                    self.assertGreater(book.file.size, 1_000_000)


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

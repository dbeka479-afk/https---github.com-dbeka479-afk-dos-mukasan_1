import io
import tempfile
from pathlib import Path
from unittest.mock import patch

import polib
from django.conf import settings
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils.translation import override

from .models import ArchiveDocument, EnsembleMember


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

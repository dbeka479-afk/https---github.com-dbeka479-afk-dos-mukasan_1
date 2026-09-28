"""Register the supplied 2017 editions without replacing other archive content."""
import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from core.models import ArchiveDocument


class Command(BaseCommand):
    help = 'Добавить русское и казахское издания книги Sulu Байдабеккызы (2017).'

    @transaction.atomic
    def handle(self, *args, **options):
        records = json.loads((Path(__file__).resolve().parents[2] / 'data' / 'archive_books.json').read_text(encoding='utf-8'))
        for record in records:
            for field in ('file', 'preview_image'):
                if not (Path(settings.MEDIA_ROOT) / record[field]).is_file():
                    raise CommandError(f'Отсутствует файл: {record[field]}')
        for record in records:
            filename = record['file']
            doc, created = ArchiveDocument.objects.get_or_create(file=filename, defaults=record)
            self.stdout.write(f'{"Добавлена" if created else "Уже в архиве"}: {doc.title_ru}')

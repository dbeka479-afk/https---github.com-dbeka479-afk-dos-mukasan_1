import re

from django.db import migrations


FIELDS = tuple(
    field + suffix
    for field in ('description', 'source')
    for suffix in ('', '_ru', '_kk', '_en')
)


def remove_old_site_mentions(value):
    if not value:
        return value
    cleaned = re.sub(
        r'^[ \t]*\[ссылка:https?://(?:www\.)?dos-mukasan\.kz(?:/[^\]\r\n]*)?\][ \t]*\r?$',
        '', value, flags=re.IGNORECASE | re.MULTILINE,
    )
    cleaned = re.sub(r'\s*//\s*Архив dos-mukasan\.kz(?=\.)', '', cleaned, flags=re.IGNORECASE)
    if re.fullmatch(
        r'(?:(?:Архив|Archive)\s+dos-mukasan\.kz|dos-mukasan\.kz\s+(?:archive|мұрағаты))',
        cleaned.strip(), flags=re.IGNORECASE,
    ):
        return ''
    return cleaned.rstrip() if cleaned != value else value


def clean_archive(apps, schema_editor):
    documents = apps.get_model('core', 'ArchiveDocument').objects.using(schema_editor.connection.alias)
    for document in documents.only('pk', *FIELDS).iterator():
        changes = {}
        for field in FIELDS:
            original = getattr(document, field)
            cleaned = remove_old_site_mentions(original)
            if cleaned != original:
                changes[field] = cleaned
        if changes:
            documents.filter(pk=document.pk).update(**changes)


class Migration(migrations.Migration):
    dependencies = [('core', '0018_history_references')]

    operations = [migrations.RunPython(clean_archive, migrations.RunPython.noop)]

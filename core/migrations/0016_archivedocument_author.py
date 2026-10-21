from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0015_alter_archivedocument_doc_type'),
    ]

    operations = [
        migrations.AddField(
            model_name='archivedocument',
            name='author',
            field=models.CharField(blank=True, help_text='Имя автора. Если не указано, используется подпись из старого заголовка.', max_length=300, verbose_name='Автор'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='author_en',
            field=models.CharField(blank=True, help_text='Имя автора. Если не указано, используется подпись из старого заголовка.', max_length=300, null=True, verbose_name='Автор'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='author_kk',
            field=models.CharField(blank=True, help_text='Имя автора. Если не указано, используется подпись из старого заголовка.', max_length=300, null=True, verbose_name='Автор'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='author_ru',
            field=models.CharField(blank=True, help_text='Имя автора. Если не указано, используется подпись из старого заголовка.', max_length=300, null=True, verbose_name='Автор'),
        ),
    ]

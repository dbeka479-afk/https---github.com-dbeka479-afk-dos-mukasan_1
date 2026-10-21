import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_album_song_album_albumphoto'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='archivedocument',
            options={'ordering': ['-year', '-created_at'], 'verbose_name': 'Документ', 'verbose_name_plural': 'Архивные документы'},
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='description',
            field=models.TextField(blank=True, verbose_name='Текст / описание'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='file',
            field=models.FileField(blank=True, upload_to='documents/', verbose_name='Файл (PDF)'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='preview_image',
            field=models.ImageField(blank=True, upload_to='doc_previews/', verbose_name='Главное фото'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='source',
            field=models.CharField(blank=True, max_length=200, verbose_name='Источник (издание)'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='year',
            field=models.IntegerField(blank=True, null=True, verbose_name='Год документа'),
        ),
        migrations.CreateModel(
            name='ArchivePhoto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='archive_photos/', verbose_name='Фото')),
                ('caption', models.CharField(blank=True, max_length=300, verbose_name='Подпись к фото')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='archive_photos', to='core.archivedocument', verbose_name='Документ')),
            ],
            options={
                'verbose_name': 'Фото документа',
                'verbose_name_plural': 'Фото документов',
                'ordering': ['order'],
            },
        ),
    ]

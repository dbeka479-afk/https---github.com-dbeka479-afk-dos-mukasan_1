from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0007_add_photo_hero'),
    ]

    operations = [
        migrations.AddField(
            model_name='photo',
            name='media_type',
            field=models.CharField(
                choices=[('photo', 'Загруженное фото'), ('youtube', 'YouTube видео'), ('url', 'Фото/видео по ссылке')],
                default='photo', max_length=20, verbose_name='Тип',
            ),
        ),
        migrations.AddField(
            model_name='photo',
            name='image_url',
            field=models.URLField(
                blank=True, verbose_name='Ссылка на фото/видео (внешняя)',
                help_text='Прямая ссылка на изображение или видео в интернете',
            ),
        ),
        migrations.AddField(
            model_name='photo',
            name='video_url',
            field=models.URLField(
                blank=True, verbose_name='Ссылка на YouTube',
                help_text='Например: https://www.youtube.com/watch?v=...',
            ),
        ),
        migrations.AlterField(
            model_name='photo',
            name='image',
            field=models.ImageField(blank=True, upload_to='photos/', verbose_name='Фото (загрузить файл)'),
        ),
        migrations.AlterModelOptions(
            name='photo',
            options={
                'ordering': ['order', '-year'],
                'verbose_name': 'Фотография / Видео',
                'verbose_name_plural': '📸 Галерея (фото и видео)',
            },
        ),
    ]

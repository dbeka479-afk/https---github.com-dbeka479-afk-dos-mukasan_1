import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0009_album_description_en_album_description_kk_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='News',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300, verbose_name='Заголовок')),
                ('title_ru', models.CharField(max_length=300, null=True, verbose_name='Заголовок')),
                ('title_kk', models.CharField(max_length=300, null=True, verbose_name='Заголовок')),
                ('title_en', models.CharField(max_length=300, null=True, verbose_name='Заголовок')),
                ('slug', models.SlugField(blank=True, help_text='Заполняется автоматически из заголовка. Можно изменить вручную.', max_length=320, unique=True, verbose_name='URL (slug)')),
                ('excerpt', models.TextField(blank=True, help_text='2-3 предложения. Показывается в списке новостей и в Open Graph при публикации в соцсетях.', verbose_name='Краткое описание (для превью)')),
                ('excerpt_ru', models.TextField(blank=True, help_text='2-3 предложения. Показывается в списке новостей и в Open Graph при публикации в соцсетях.', null=True, verbose_name='Краткое описание (для превью)')),
                ('excerpt_kk', models.TextField(blank=True, help_text='2-3 предложения. Показывается в списке новостей и в Open Graph при публикации в соцсетях.', null=True, verbose_name='Краткое описание (для превью)')),
                ('excerpt_en', models.TextField(blank=True, help_text='2-3 предложения. Показывается в списке новостей и в Open Graph при публикации в соцсетях.', null=True, verbose_name='Краткое описание (для превью)')),
                ('content', models.TextField(blank=True, help_text='Поддерживаются теги форматирования:\n[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · [подзаголовок]...[/подзаголовок] · [абзац]...[/абзац] · [центр]...[/центр] · [по_ширине]...[/по_ширине] · [разделитель] · [ссылка:https://...] · [фото:1] · [фото:1 половина] · [фото_с_текстом:1]...[/фото_с_текстом]', verbose_name='Текст новости')),
                ('content_ru', models.TextField(blank=True, help_text='Поддерживаются теги форматирования:\n[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · [подзаголовок]...[/подзаголовок] · [абзац]...[/абзац] · [центр]...[/центр] · [по_ширине]...[/по_ширине] · [разделитель] · [ссылка:https://...] · [фото:1] · [фото:1 половина] · [фото_с_текстом:1]...[/фото_с_текстом]', null=True, verbose_name='Текст новости')),
                ('content_kk', models.TextField(blank=True, help_text='Поддерживаются теги форматирования:\n[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · [подзаголовок]...[/подзаголовок] · [абзац]...[/абзац] · [центр]...[/центр] · [по_ширине]...[/по_ширине] · [разделитель] · [ссылка:https://...] · [фото:1] · [фото:1 половина] · [фото_с_текстом:1]...[/фото_с_текстом]', null=True, verbose_name='Текст новости')),
                ('content_en', models.TextField(blank=True, help_text='Поддерживаются теги форматирования:\n[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · [подзаголовок]...[/подзаголовок] · [абзац]...[/абзац] · [центр]...[/центр] · [по_ширине]...[/по_ширине] · [разделитель] · [ссылка:https://...] · [фото:1] · [фото:1 половина] · [фото_с_текстом:1]...[/фото_с_текстом]', null=True, verbose_name='Текст новости')),
                ('image', models.ImageField(blank=True, help_text='Рекомендуется: 1200×630 пикселей. Показывается в списке и в соцсетях.', upload_to='news/', verbose_name='Обложка (загрузить фото)')),
                ('image_url', models.URLField(blank=True, help_text='Если фото не загружать — можно указать прямую ссылку. Загруженное фото важнее — внешняя ссылка используется только если нет загруженного.', verbose_name='Обложка (внешняя ссылка на фото)')),
                ('is_event', models.BooleanField(default=False, help_text='Включи, если новость — анонс концерта или мероприятия. Появится дата и кнопка билетов.', verbose_name='Это анонс события / концерта')),
                ('event_date', models.DateField(blank=True, help_text='Когда состоится концерт или мероприятие.', null=True, verbose_name='Дата события (концерта)')),
                ('event_place', models.CharField(blank=True, help_text='Например: Алматы, Дворец Республики', max_length=300, verbose_name='Место проведения')),
                ('event_place_ru', models.CharField(blank=True, help_text='Например: Алматы, Дворец Республики', max_length=300, null=True, verbose_name='Место проведения')),
                ('event_place_kk', models.CharField(blank=True, help_text='Например: Алматы, Дворец Республики', max_length=300, null=True, verbose_name='Место проведения')),
                ('event_place_en', models.CharField(blank=True, help_text='Например: Алматы, Дворец Республики', max_length=300, null=True, verbose_name='Место проведения')),
                ('ticket_url', models.URLField(blank=True, help_text='Ссылка на сайт продажи билетов (kassir.kz, ticketon.kz и др.). Откроется в новой вкладке. Встраивание не используется — просто кнопка.', verbose_name='Ссылка на покупку билетов')),
                ('status', models.CharField(choices=[('draft', 'Черновик'), ('published', 'Опубликовано'), ('hidden', 'Скрыто')], default='draft', help_text='Черновик — невидим на сайте. Опубликовано — видят все. Скрыто — убрано временно.', max_length=20, verbose_name='Статус')),
                ('published_at', models.DateTimeField(blank=True, help_text='Заполняется автоматически при первой публикации.', null=True, verbose_name='Дата публикации')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Создано')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Обновлено')),
            ],
            options={
                'verbose_name': 'Новость',
                'verbose_name_plural': 'Новости',
                'ordering': ['-published_at', '-created_at'],
            },
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='file',
            field=models.FileField(blank=True, upload_to='documents/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['pdf'])], verbose_name='Файл (PDF)'),
        ),
        migrations.AlterField(
            model_name='song',
            name='audio_file',
            field=models.FileField(upload_to='music/', validators=[django.core.validators.FileExtensionValidator(allowed_extensions=['mp3', 'ogg', 'wav', 'flac', 'm4a'])], verbose_name='MP3 файл'),
        ),
        migrations.CreateModel(
            name='NewsPhoto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='news/photos/', verbose_name='Фото')),
                ('caption', models.CharField(blank=True, max_length=300, verbose_name='Подпись')),
                ('caption_ru', models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись')),
                ('caption_kk', models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись')),
                ('caption_en', models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
                ('news', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='photos', to='core.news', verbose_name='Новость')),
            ],
            options={
                'verbose_name': 'Фото к новости',
                'verbose_name_plural': 'Фото к новости',
                'ordering': ['order'],
            },
        ),
    ]

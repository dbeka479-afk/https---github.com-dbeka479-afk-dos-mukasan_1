from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0008_photo_media_fields'),
    ]

    operations = [
        migrations.AddField(
            model_name='album',
            name='description_en',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='album',
            name='description_kk',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='album',
            name='description_ru',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='album',
            name='title_en',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='album',
            name='title_kk',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='album',
            name='title_ru',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='albumphoto',
            name='caption_en',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='albumphoto',
            name='caption_kk',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='albumphoto',
            name='caption_ru',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='description_en',
            field=models.TextField(blank=True, null=True, verbose_name='Текст / описание'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='description_kk',
            field=models.TextField(blank=True, null=True, verbose_name='Текст / описание'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='description_ru',
            field=models.TextField(blank=True, null=True, verbose_name='Текст / описание'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='source_en',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Источник (издание)'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='source_kk',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Источник (издание)'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='source_ru',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Источник (издание)'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='title_en',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='title_kk',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='title_ru',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='archivephoto',
            name='caption_en',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись к фото'),
        ),
        migrations.AddField(
            model_name='archivephoto',
            name='caption_kk',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись к фото'),
        ),
        migrations.AddField(
            model_name='archivephoto',
            name='caption_ru',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись к фото'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='achievements_en',
            field=models.TextField(blank=True, help_text='Каждое с новой строки', null=True, verbose_name='Награды и звания'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='achievements_kk',
            field=models.TextField(blank=True, help_text='Каждое с новой строки', null=True, verbose_name='Награды и звания'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='achievements_ru',
            field=models.TextField(blank=True, help_text='Каждое с новой строки', null=True, verbose_name='Награды и звания'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_full_en',
            field=models.TextField(blank=True, help_text='Подробная биография для отдельной страницы', null=True, verbose_name='Полная биография'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_full_kk',
            field=models.TextField(blank=True, help_text='Подробная биография для отдельной страницы', null=True, verbose_name='Полная биография'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_full_ru',
            field=models.TextField(blank=True, help_text='Подробная биография для отдельной страницы', null=True, verbose_name='Полная биография'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_short_en',
            field=models.TextField(blank=True, help_text='2-3 предложения для отображения в списке', null=True, verbose_name='Краткая биография (для карточки)'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_short_kk',
            field=models.TextField(blank=True, help_text='2-3 предложения для отображения в списке', null=True, verbose_name='Краткая биография (для карточки)'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_short_ru',
            field=models.TextField(blank=True, help_text='2-3 предложения для отображения в списке', null=True, verbose_name='Краткая биография (для карточки)'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='birth_place_en',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Место рождения'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='birth_place_kk',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Место рождения'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='birth_place_ru',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Место рождения'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='name_en',
            field=models.CharField(max_length=200, null=True, verbose_name='Полное имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='name_kk',
            field=models.CharField(max_length=200, null=True, verbose_name='Полное имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='name_ru',
            field=models.CharField(max_length=200, null=True, verbose_name='Полное имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='nickname_en',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Псевдоним / краткое имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='nickname_kk',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Псевдоним / краткое имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='nickname_ru',
            field=models.CharField(blank=True, max_length=200, null=True, verbose_name='Псевдоним / краткое имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='role_en',
            field=models.CharField(max_length=200, null=True, verbose_name='Роль / инструмент'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='role_kk',
            field=models.CharField(max_length=200, null=True, verbose_name='Роль / инструмент'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='role_ru',
            field=models.CharField(max_length=200, null=True, verbose_name='Роль / инструмент'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='years_in_ensemble_en',
            field=models.CharField(blank=True, help_text='Например: 1967–1985', max_length=100, null=True, verbose_name='Годы в ансамбле'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='years_in_ensemble_kk',
            field=models.CharField(blank=True, help_text='Например: 1967–1985', max_length=100, null=True, verbose_name='Годы в ансамбле'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='years_in_ensemble_ru',
            field=models.CharField(blank=True, help_text='Например: 1967–1985', max_length=100, null=True, verbose_name='Годы в ансамбле'),
        ),
        migrations.AddField(
            model_name='memberphoto',
            name='caption_en',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='memberphoto',
            name='caption_kk',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='memberphoto',
            name='caption_ru',
            field=models.CharField(blank=True, max_length=300, null=True, verbose_name='Подпись'),
        ),
        migrations.AddField(
            model_name='photo',
            name='description_en',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='photo',
            name='description_kk',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='photo',
            name='description_ru',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='photo',
            name='title_en',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='photo',
            name='title_kk',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='photo',
            name='title_ru',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='song',
            name='description_en',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='song',
            name='description_kk',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='song',
            name='description_ru',
            field=models.TextField(blank=True, null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='song',
            name='title_en',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='song',
            name='title_kk',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='song',
            name='title_ru',
            field=models.CharField(max_length=300, null=True, verbose_name='Название'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='description_en',
            field=models.TextField(null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='description_kk',
            field=models.TextField(null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='description_ru',
            field=models.TextField(null=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='title_en',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='title_kk',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
        migrations.AddField(
            model_name='timelineevent',
            name='title_ru',
            field=models.CharField(max_length=300, null=True, verbose_name='Заголовок'),
        ),
    ]

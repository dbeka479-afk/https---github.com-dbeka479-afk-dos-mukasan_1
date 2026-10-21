from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='ArchiveDocument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300, verbose_name='Заголовок')),
                ('doc_type', models.CharField(choices=[('article', 'Статья'), ('pdf', 'PDF документ'), ('newspaper', 'Газетная статья'), ('certificate', 'Грамота'), ('other', 'Другое')], default='article', max_length=50, verbose_name='Тип')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('file', models.FileField(blank=True, upload_to='documents/', verbose_name='Файл')),
                ('preview_image', models.ImageField(blank=True, upload_to='doc_previews/', verbose_name='Превью')),
                ('year', models.IntegerField(blank=True, null=True, verbose_name='Год')),
                ('source', models.CharField(blank=True, max_length=200, verbose_name='Источник')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Добавлено')),
            ],
            options={
                'verbose_name': 'Документ',
                'verbose_name_plural': 'Архивные документы',
                'ordering': ['-year'],
            },
        ),
        migrations.CreateModel(
            name='EnsembleMember',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='Имя')),
                ('role', models.CharField(max_length=200, verbose_name='Роль / инструмент')),
                ('bio', models.TextField(blank=True, verbose_name='Биография')),
                ('photo', models.ImageField(blank=True, upload_to='members/', verbose_name='Фото')),
                ('birth_year', models.IntegerField(blank=True, null=True, verbose_name='Год рождения')),
                ('is_featured', models.BooleanField(default=False, verbose_name='Ключевой участник')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
            ],
            options={
                'verbose_name': 'Участник',
                'verbose_name_plural': 'Участники ансамбля',
                'ordering': ['order'],
            },
        ),
        migrations.CreateModel(
            name='Photo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300, verbose_name='Заголовок')),
                ('image', models.ImageField(upload_to='photos/', verbose_name='Изображение')),
                ('category', models.CharField(choices=[('concert', 'Концерты'), ('backstage', 'За кулисами'), ('archive', 'Архивные фото'), ('newspaper', 'Пресса')], default='archive', max_length=50, verbose_name='Категория')),
                ('year', models.IntegerField(blank=True, null=True, verbose_name='Год')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
            ],
            options={
                'verbose_name': 'Фотография',
                'verbose_name_plural': 'Фотографии',
                'ordering': ['order', '-year'],
            },
        ),
        migrations.CreateModel(
            name='Song',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300, verbose_name='Название')),
                ('year', models.IntegerField(blank=True, null=True, verbose_name='Год')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('audio_file', models.FileField(upload_to='music/', verbose_name='MP3 файл')),
                ('cover_image', models.ImageField(blank=True, upload_to='covers/', verbose_name='Обложка')),
                ('duration', models.CharField(blank=True, max_length=20, verbose_name='Длительность')),
                ('is_featured', models.BooleanField(default=False, verbose_name='На главной')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
            ],
            options={
                'verbose_name': 'Песня',
                'verbose_name_plural': 'Песни',
                'ordering': ['order', 'year'],
            },
        ),
        migrations.CreateModel(
            name='TimelineEvent',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('year', models.IntegerField(verbose_name='Год')),
                ('title', models.CharField(max_length=300, verbose_name='Заголовок')),
                ('description', models.TextField(verbose_name='Описание')),
                ('image', models.ImageField(blank=True, upload_to='timeline/', verbose_name='Фото')),
                ('is_milestone', models.BooleanField(default=False, verbose_name='Ключевое событие')),
            ],
            options={
                'verbose_name': 'Событие',
                'verbose_name_plural': 'История (Timeline)',
                'ordering': ['year'],
            },
        ),
    ]

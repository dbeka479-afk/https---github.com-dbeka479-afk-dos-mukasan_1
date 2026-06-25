from django.db import models
from django.core.validators import FileExtensionValidator


class EnsembleMember(models.Model):
    ROLE_CHOICES = [
        ('vocalist',    'Вокалист'),
        ('guitarist',   'Гитарист'),
        ('bassist',     'Басист'),
        ('drummer',     'Ударник'),
        ('keyboardist', 'Клавишник'),
        ('multi',       'Мультиинструменталист'),
        ('other',       'Другое'),
    ]

    # Основное
    name        = models.CharField("Полное имя", max_length=200)
    nickname    = models.CharField("Псевдоним / краткое имя", max_length=200, blank=True)
    role        = models.CharField("Роль / инструмент", max_length=200)
    role_type   = models.CharField("Тип роли", max_length=50, choices=ROLE_CHOICES, default='vocalist', blank=True)

    # Фото
    photo       = models.ImageField("Главное фото (для карточки на странице участников)", upload_to='members/', blank=True)
    photo_hero  = models.ImageField("Фото для страницы участника (фон сверху)", upload_to='members/', blank=True)
    photo_young = models.ImageField("Фото в молодости (в ансамбле)", upload_to='members/', blank=True)

    # Даты
    birth_date  = models.DateField("Дата рождения", null=True, blank=True)
    death_date  = models.DateField("Дата смерти", null=True, blank=True,
                                    help_text="Оставьте пустым если жив")
    birth_place = models.CharField("Место рождения", max_length=300, blank=True)

    # Годы в ансамбле
    years_in_ensemble = models.CharField(
        "Годы в ансамбле",
        max_length=100, blank=True,
        help_text="Например: 1967–1985"
    )

    # Биография
    bio_short   = models.TextField("Краткая биография (для карточки)", blank=True,
                                    help_text="2-3 предложения для отображения в списке")
    bio_full    = models.TextField("Полная биография", blank=True,
                                    help_text="Подробная биография для отдельной страницы")

    # Достижения и звания
    achievements = models.TextField("Награды и звания", blank=True,
                                     help_text="Каждое с новой строки")

    # Выделение
    is_featured  = models.BooleanField("Ключевой участник (Досым Сулеев)", default=False)
    is_founding  = models.BooleanField("Основатель ансамбля", default=False)
    order        = models.IntegerField("Порядок отображения", default=0)

    class Meta:
        verbose_name        = "Участник"
        verbose_name_plural = "Участники ансамбля"
        ordering            = ['order', 'name']

    def __str__(self):
        return self.name

    @property
    def is_alive(self):
        return self.death_date is None

    @property
    def age_or_years(self):
        """Возраст или годы жизни"""
        from datetime import date
        if self.birth_date:
            if self.death_date:
                return f"{self.birth_date.year} — {self.death_date.year}"
            else:
                today = date.today()
                age = today.year - self.birth_date.year
                return f"{age} лет"
        return ""


class MemberPhoto(models.Model):
    """Дополнительные фотографии участника"""
    member  = models.ForeignKey(
        EnsembleMember,
        on_delete=models.CASCADE,
        related_name='member_photos',
        verbose_name="Участник"
    )
    image   = models.ImageField("Фото", upload_to='members/gallery/')
    caption = models.CharField("Подпись", max_length=300, blank=True)
    year    = models.IntegerField("Год фото", null=True, blank=True)
    order   = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Фото участника"
        verbose_name_plural = "Фото участника"
        ordering            = ['order', 'year']

    def __str__(self):
        return f"{self.member.name} — фото"


class Album(models.Model):
    TYPE_CHOICES = [
        ('studio',  'Студийный альбом'),
        ('live',    'Концертная запись'),
        ('singles', 'Сборник синглов'),
        ('best',    'Лучшие хиты'),
    ]
    title       = models.CharField("Название", max_length=300)
    year        = models.IntegerField("Год выпуска", null=True, blank=True)
    album_type  = models.CharField("Тип", max_length=50, choices=TYPE_CHOICES, default='studio')
    description = models.TextField("Описание", blank=True)
    cover       = models.ImageField("Обложка", upload_to='albums/covers/', blank=True)
    order       = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Альбом"
        verbose_name_plural = "Альбомы"
        ordering            = ['order', 'year']

    def __str__(self):
        return f"{self.title} ({self.year})"


class AlbumPhoto(models.Model):
    album   = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='photos', verbose_name="Альбом")
    image   = models.ImageField("Фото", upload_to='albums/photos/')
    caption = models.CharField("Подпись", max_length=300, blank=True)
    order   = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Фото альбома"
        verbose_name_plural = "Фото альбома"
        ordering            = ['order']

    def __str__(self):
        return f"{self.album.title} — фото {self.order}"


class Song(models.Model):
    title       = models.CharField("Название", max_length=300)
    album       = models.ForeignKey(Album, on_delete=models.SET_NULL, null=True, blank=True, related_name='songs', verbose_name="Альбом")
    year        = models.IntegerField("Год", null=True, blank=True)
    description = models.TextField("Описание", blank=True)
    audio_file  = models.FileField(
        "MP3 файл", upload_to='music/',
        validators=[FileExtensionValidator(allowed_extensions=['mp3', 'ogg', 'wav', 'flac', 'm4a'])]
    )
    cover_image = models.ImageField("Обложка", upload_to='covers/', blank=True)
    duration    = models.CharField("Длительность", max_length=20, blank=True)
    is_featured = models.BooleanField("На главной", default=False)
    order       = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Песня"
        verbose_name_plural = "Песни"
        ordering            = ['order', 'year']

    def __str__(self):
        return f"{self.title} ({self.year})"


class Photo(models.Model):
    CATEGORIES = [
        ('concert',   'Концерты'),
        ('backstage', 'За кулисами'),
        ('archive',   'Архивные фото'),
        ('newspaper', 'Пресса'),
    ]
    MEDIA_TYPES = [
        ('photo',   'Загруженное фото'),
        ('youtube', 'YouTube видео'),
        ('url',     'Фото/видео по ссылке'),
    ]
    title       = models.CharField("Заголовок", max_length=300)
    media_type  = models.CharField("Тип", max_length=20, choices=MEDIA_TYPES, default='photo')
    image       = models.ImageField("Фото (загрузить файл)", upload_to='photos/', blank=True)
    image_url   = models.URLField("Ссылка на фото/видео (внешняя)", blank=True,
                                  help_text="Прямая ссылка на изображение или видео в интернете")
    video_url   = models.URLField("Ссылка на YouTube", blank=True,
                                  help_text="Например: https://www.youtube.com/watch?v=...")
    category    = models.CharField("Категория", max_length=50, choices=CATEGORIES, default='archive')
    year        = models.IntegerField("Год", null=True, blank=True)
    description = models.TextField("Описание", blank=True)
    order       = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Фотография / Видео"
        verbose_name_plural = "📸 Галерея (фото и видео)"
        ordering            = ['order', '-year']

    def __str__(self):
        return self.title

    def _youtube_id(self):
        from urllib.parse import urlparse, parse_qs
        import re
        url = self.video_url or ''
        # youtu.be/ID, shorts/ID, live/ID, embed/ID
        m = re.search(r'(?:youtu\.be/|youtube\.com/(?:shorts/|live/|embed/))([a-zA-Z0-9_-]{11})', url)
        if m:
            return m.group(1)
        # youtube.com/watch?v=ID (работает даже с &list=..., mobile m.youtube.com и т.д.)
        try:
            params = parse_qs(urlparse(url).query)
            vid = params.get('v', [None])[0]
            if vid and re.fullmatch(r'[a-zA-Z0-9_-]{11}', vid):
                return vid
        except Exception:
            pass
        return None

    @property
    def thumbnail_url(self):
        if self.media_type == 'youtube':
            vid = self._youtube_id()
            return f'https://img.youtube.com/vi/{vid}/hqdefault.jpg' if vid else ''
        if self.media_type == 'url':
            return self.image_url
        return self.image.url if self.image else ''

    @property
    def embed_url(self):
        if self.media_type == 'youtube':
            vid = self._youtube_id()
            return f'https://www.youtube-nocookie.com/embed/{vid}' if vid else ''
        return ''


class ArchiveDocument(models.Model):
    TYPES = [
        ('article',     'Статья'),
        ('newspaper',   'Газетная статья'),
        ('certificate', 'Награды'),
    ]
    title         = models.CharField("Заголовок", max_length=300)
    doc_type      = models.CharField("Тип", max_length=50, choices=TYPES, default='article')

    # ← НОВОЕ: точная дата публикации
    pub_date      = models.DateField(
        "Точная дата публикации",
        null=True, blank=True,
        help_text="Например: 1969-03-16 (год-месяц-день). Если дата неизвестна — оставьте пустым."
    )
    year          = models.IntegerField(
        "Год документа",
        null=True, blank=True,
        help_text="Заполняется автоматически из даты. Или введите вручную если дата неизвестна."
    )

    preview_image = models.ImageField("Обложка", upload_to='doc_previews/', blank=True)
    description   = models.TextField("Текст / описание", blank=True)
    file          = models.FileField(
        "Файл (PDF)", upload_to='documents/', blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    source        = models.CharField("Источник (издание)", max_length=200, blank=True)
    created_at    = models.DateTimeField("Дата добавления", auto_now_add=True)

    class Meta:
        verbose_name        = "Документ"
        verbose_name_plural = "Архивные документы"
        ordering            = ['-year', '-pub_date', '-created_at']

    def save(self, *args, **kwargs):
        # Автоматически заполняем год из точной даты
        if self.pub_date and not self.year:
            self.year = self.pub_date.year
        super().save(*args, **kwargs)

    def __str__(self):
        date_str = self.pub_date.strftime("%d.%m.%Y") if self.pub_date else str(self.year or '?')
        return f"{self.get_doc_type_display()}: {self.title} ({date_str})"


class ArchivePhoto(models.Model):
    """Дополнительные фотографии внутри архивного документа"""
    document = models.ForeignKey(
        ArchiveDocument,
        on_delete=models.CASCADE,
        related_name='archive_photos',
        verbose_name="Документ"
    )
    image   = models.ImageField("Фото", upload_to='archive_photos/')
    caption = models.CharField("Подпись к фото", max_length=300, blank=True)
    order   = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Фото документа"
        verbose_name_plural = "Фото документов"
        ordering            = ['order']

    def __str__(self):
        return f"Фото к: {self.document.title}"


class News(models.Model):
    STATUS_CHOICES = [
        ('draft',     'Черновик'),
        ('published', 'Опубликовано'),
        ('hidden',    'Скрыто'),
    ]

    title       = models.CharField("Заголовок", max_length=300)
    slug        = models.SlugField(
        "URL (slug)", max_length=320, unique=True, blank=True,
        help_text="Заполняется автоматически из заголовка. Можно изменить вручную."
    )
    excerpt     = models.TextField(
        "Краткое описание (для превью)", blank=True,
        help_text="2-3 предложения. Показывается в списке новостей и в Open Graph при публикации в соцсетях."
    )
    content     = models.TextField(
        "Текст новости", blank=True,
        help_text=(
            "Поддерживаются теги форматирования:\n"
            "[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · "
            "[подзаголовок]...[/подзаголовок] · [абзац]...[/абзац] · [центр]...[/центр] · "
            "[по_ширине]...[/по_ширине] · [разделитель] · [ссылка:https://...] · "
            "[фото:1] · [фото:1 половина] · [фото_с_текстом:1]...[/фото_с_текстом]"
        )
    )

    # Главная обложка
    image       = models.ImageField(
        "Обложка (загрузить фото)", upload_to='news/', blank=True,
        help_text="Рекомендуется: 1200×630 пикселей. Показывается в списке и в соцсетях."
    )
    image_url   = models.URLField(
        "Обложка (внешняя ссылка на фото)", blank=True,
        help_text="Если фото не загружать — можно указать прямую ссылку. "
                  "Загруженное фото важнее — внешняя ссылка используется только если нет загруженного."
    )

    # Концерт/событие (необязательные поля)
    is_event    = models.BooleanField(
        "Это анонс события / концерта", default=False,
        help_text="Включи, если новость — анонс концерта или мероприятия. Появится дата и кнопка билетов."
    )
    event_date  = models.DateField(
        "Дата события (концерта)", null=True, blank=True,
        help_text="Когда состоится концерт или мероприятие."
    )
    event_place = models.CharField(
        "Место проведения", max_length=300, blank=True,
        help_text="Например: Алматы, Дворец Республики"
    )
    ticket_url  = models.URLField(
        "Ссылка на покупку билетов", blank=True,
        help_text="Ссылка на сайт продажи билетов (kassir.kz, ticketon.kz и др.). "
                  "Откроется в новой вкладке. Встраивание не используется — просто кнопка."
    )

    # Публикация
    status      = models.CharField(
        "Статус", max_length=20, choices=STATUS_CHOICES, default='draft',
        help_text="Черновик — невидим на сайте. Опубликовано — видят все. Скрыто — убрано временно."
    )
    published_at = models.DateTimeField(
        "Дата публикации", null=True, blank=True,
        help_text="Заполняется автоматически при первой публикации."
    )
    created_at  = models.DateTimeField("Создано", auto_now_add=True)
    updated_at  = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name        = "Новость"
        verbose_name_plural = "Новости"
        ordering            = ['-published_at', '-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Автогенерация slug из заголовка
        if not self.slug:
            from django.utils.text import slugify
            import time
            base = slugify(self.title, allow_unicode=True)
            if not base:
                base = f"news-{int(time.time())}"
            slug = base
            n = 1
            while News.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        # Автозапись даты публикации при первой публикации
        if self.status == 'published' and not self.published_at:
            from django.utils import timezone
            self.published_at = timezone.now()
        super().save(*args, **kwargs)

    @property
    def cover_url(self):
        """Возвращает URL обложки: загруженное фото или внешняя ссылка как запасной вариант."""
        if self.image:
            return self.image.url
        return self.image_url or ''


class NewsPhoto(models.Model):
    """Дополнительные фотографии к новости (используются через [фото:N] в тексте)."""
    news    = models.ForeignKey(
        News, on_delete=models.CASCADE, related_name='photos', verbose_name="Новость"
    )
    image   = models.ImageField("Фото", upload_to='news/photos/')
    caption = models.CharField("Подпись", max_length=300, blank=True)
    order   = models.IntegerField("Порядок", default=0)

    class Meta:
        verbose_name        = "Фото к новости"
        verbose_name_plural = "Фото к новости"
        ordering            = ['order']

    def __str__(self):
        return f"Фото к: {self.news.title}"


class TimelineEvent(models.Model):
    year         = models.IntegerField("Год")
    title        = models.CharField("Заголовок", max_length=300)
    description  = models.TextField("Описание")
    image        = models.ImageField("Фото", upload_to='timeline/', blank=True)
    is_milestone = models.BooleanField("Ключевое событие", default=False)

    class Meta:
        verbose_name        = "Событие"
        verbose_name_plural = "История (Timeline)"
        ordering            = ['year']

    @property
    def decade(self):
        return (self.year // 10) * 10

    def __str__(self):
        return f"{self.year} — {self.title}"

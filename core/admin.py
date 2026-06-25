from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline
from unfold.admin import ModelAdmin as UnfoldModelAdmin, TabularInline as UnfoldTabularInline
from auditlog.registry import auditlog
from .models import (EnsembleMember, MemberPhoto, Album, AlbumPhoto, Song,
                     Photo, ArchiveDocument, ArchivePhoto, TimelineEvent,
                     News, NewsPhoto)

# ─── Регистрация в журнале действий ──────────────────────────
auditlog.register(EnsembleMember)
auditlog.register(Album)
auditlog.register(Song)
auditlog.register(Photo)
auditlog.register(ArchiveDocument)
auditlog.register(TimelineEvent)
auditlog.register(News)


# ─── Гибридные базовые классы (unfold + modeltranslation) ────
class UnfoldTranslationAdmin(UnfoldModelAdmin, TranslationAdmin):
    pass


class UnfoldTranslationTabularInline(UnfoldTabularInline, TranslationTabularInline):
    pass


# ─── Inlines ─────────────────────────────────────────────────

class MemberPhotoInline(UnfoldTranslationTabularInline):
    model   = MemberPhoto
    extra   = 2
    fields  = ('image', 'caption', 'year', 'order', 'preview')
    readonly_fields = ('preview',)
    verbose_name        = "Фото участника"
    verbose_name_plural = "Фотографии участника"

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:70px;border-radius:6px;object-fit:cover">',
                obj.image.url
            )
        return "—"
    preview.short_description = "Превью"


class AlbumPhotoInline(UnfoldTranslationTabularInline):
    model   = AlbumPhoto
    extra   = 2
    fields  = ('image', 'caption', 'order', 'preview')
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:50px;border-radius:4px;object-fit:cover">',
                obj.image.url
            )
        return "—"
    preview.short_description = "Превью"


class SongInline(UnfoldTabularInline):
    model  = Song
    extra  = 2
    fields = ('title', 'audio_file', 'duration', 'order')


class ArchivePhotoInline(UnfoldTranslationTabularInline):
    model   = ArchivePhoto
    extra   = 2
    fields  = ('image', 'caption', 'order', 'preview')
    readonly_fields = ('preview',)
    verbose_name        = "Фото к документу"
    verbose_name_plural = "Фотографии к документу"

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:70px;border-radius:6px;object-fit:cover">',
                obj.image.url
            )
        return "—"
    preview.short_description = "Превью"


# ─── Admin-классы ─────────────────────────────────────────────

@admin.register(EnsembleMember)
class EnsembleMemberAdmin(UnfoldTranslationAdmin):
    list_display  = ('thumb', 'name', 'role', 'is_founding', 'is_featured', 'order')
    list_editable = ('is_founding', 'is_featured', 'order')
    list_filter   = ('is_founding', 'is_featured')
    search_fields = ('name', 'role')
    inlines       = [MemberPhotoInline]

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'nickname', 'role', 'role_type', 'order')
        }),
        ('Фотографии', {
            'fields': ('photo', 'photo_hero', 'photo_young'),
            'description': (
                'Главное фото — карточка участника. '
                'Фото-герой — фон страницы участника (широкое). '
                'Молодость — боковая панель.'
            ),
        }),
        ('Даты и место', {
            'fields': ('birth_date', 'birth_place', 'death_date', 'years_in_ensemble')
        }),
        ('Биография', {
            'fields': ('bio_short', 'bio_full', 'achievements')
        }),
        ('Отметки', {
            'fields': ('is_founding', 'is_featured'),
            'description': (
                'Основатель — отображается в разделе «Основатели» на странице Истории. '
                'Ключевой участник — выделяется в общем списке.'
            ),
        }),
    )

    class Media:
        js  = ('core/js/bio_toolbar.js',)
        css = {'all': ('core/css/bio_toolbar.css',)}

    def thumb(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="height:44px;width:44px;border-radius:50%;object-fit:cover;object-position:top">',
                obj.photo.url
            )
        initials = obj.name[:1] if obj.name else '?'
        return format_html(
            '<div style="height:44px;width:44px;border-radius:50%;background:#1a1505;'
            'display:flex;align-items:center;justify-content:center;'
            'font-size:1.1rem;color:#e2d797;font-weight:700">{}</div>',
            initials
        )
    thumb.short_description = ""


@admin.register(Album)
class AlbumAdmin(UnfoldTranslationAdmin):
    list_display  = ('cover_preview', 'title', 'year', 'album_type', 'songs_count', 'photos_count')
    list_filter   = ('album_type', 'year')
    search_fields = ('title',)
    inlines       = [AlbumPhotoInline, SongInline]

    def cover_preview(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" style="height:48px;width:48px;border-radius:6px;object-fit:cover">',
                obj.cover.url
            )
        return mark_safe(
            '<div style="height:48px;width:48px;border-radius:6px;background:#111;'
            'display:flex;align-items:center;justify-content:center;color:#555;font-size:1.2rem">♪</div>'
        )
    cover_preview.short_description = ""

    def songs_count(self, obj):
        c = obj.songs.count()
        return format_html('🎵 {}', c) if c else '—'
    songs_count.short_description = "Песен"

    def photos_count(self, obj):
        c = obj.photos.count()
        return format_html('📷 {}', c) if c else '—'
    photos_count.short_description = "Фото"


@admin.register(Song)
class SongAdmin(UnfoldTranslationAdmin):
    list_display  = ('title', 'album', 'year', 'is_featured', 'duration')
    list_editable = ('is_featured',)
    list_filter   = ('is_featured', 'album')
    search_fields = ('title',)


@admin.register(Photo)
class PhotoAdmin(UnfoldTranslationAdmin):
    list_display  = ('thumb', 'title', 'media_type', 'category', 'year')
    list_filter   = ('media_type', 'category')
    search_fields = ('title',)

    fieldsets = (
        ('Основное', {
            'fields': ('title', 'media_type', 'category', 'year', 'description', 'order'),
        }),
        ('Фото (загрузить файл)', {
            'fields': ('image',),
            'description': 'Тип = «Загруженное фото»',
            'classes': ('collapse',),
        }),
        ('Внешняя ссылка', {
            'fields': ('image_url',),
            'description': 'Прямая ссылка на изображение. Тип = «Фото/видео по ссылке»',
            'classes': ('collapse',),
        }),
        ('YouTube', {
            'fields': ('video_url',),
            'description': 'Ссылка на YouTube. Тип = «YouTube видео»',
            'classes': ('collapse',),
        }),
    )

    def thumb(self, obj):
        url = obj.thumbnail_url
        if url:
            return format_html(
                '<img src="{}" style="height:48px;width:48px;border-radius:6px;object-fit:cover">',
                url
            )
        if obj.media_type == 'youtube':
            return mark_safe(
                '<div style="height:48px;width:48px;border-radius:6px;background:#c00;'
                'display:flex;align-items:center;justify-content:center;color:#fff;font-size:0.8rem;font-weight:700">▶</div>'
            )
        return '—'
    thumb.short_description = ""


@admin.register(ArchiveDocument)
class ArchiveDocumentAdmin(UnfoldTranslationAdmin):
    list_display   = ('thumb', 'title', 'doc_type', 'year', 'source', 'photos_count')
    list_filter    = ('doc_type', 'year')
    search_fields  = ('title', 'source')
    date_hierarchy = 'pub_date'

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'doc_type', 'source', 'pub_date', 'year')
        }),
        ('Обложка', {
            'fields': ('preview_image',),
        }),
        ('Текст / описание', {
            'fields': ('description',),
            'description': 'Полный текст статьи или краткое описание'
        }),
        ('Файл', {
            'fields': ('file',),
            'classes': ('collapse',),
            'description': 'PDF или другой файл (необязательно)'
        }),
    )

    inlines = [ArchivePhotoInline]

    def thumb(self, obj):
        if obj.preview_image:
            return format_html(
                '<img src="{}" style="height:44px;width:44px;border-radius:6px;object-fit:cover">',
                obj.preview_image.url
            )
        icons = {'article': '📰', 'newspaper': '🗞', 'certificate': '🏆'}
        return format_html(
            '<div style="height:44px;width:44px;border-radius:6px;background:#111;'
            'display:flex;align-items:center;justify-content:center;font-size:1.3rem">{}</div>',
            icons.get(obj.doc_type, '📄')
        )
    thumb.short_description = ""

    def photos_count(self, obj):
        c = obj.archive_photos.count()
        return format_html('📷 {}', c) if c else '—'
    photos_count.short_description = "Фото"

    def save_model(self, request, obj, form, change):
        if obj.pub_date and not obj.year:
            obj.year = obj.pub_date.year
        super().save_model(request, obj, form, change)


@admin.register(TimelineEvent)
class TimelineEventAdmin(UnfoldTranslationAdmin):
    list_display  = ('year', 'title', 'is_milestone')
    list_editable = ('is_milestone',)
    ordering      = ('year',)


class NewsPhotoInline(UnfoldTranslationTabularInline):
    model   = NewsPhoto
    extra   = 2
    fields  = ('image', 'caption', 'order', 'preview')
    readonly_fields = ('preview',)
    verbose_name        = "Фото к новости"
    verbose_name_plural = "Фотографии (используй [фото:1], [фото:2] в тексте)"

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:70px;border-radius:6px;object-fit:cover">',
                obj.image.url
            )
        return "—"
    preview.short_description = "Превью"


@admin.register(News)
class NewsAdmin(UnfoldTranslationAdmin):
    list_display   = ('cover_thumb', 'title', 'status_badge', 'is_event', 'event_date', 'published_at')
    list_filter    = ('status', 'is_event')
    search_fields  = ('title', 'excerpt', 'content')
    prepopulated_fields = {}  # slug заполняется через save() в модели
    readonly_fields = ('slug', 'published_at', 'created_at', 'updated_at', 'cover_preview')
    inlines        = [NewsPhotoInline]

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'slug', 'status', 'published_at'),
            'description': (
                '<b>Статус:</b> Черновик — невидим на сайте. '
                'Опубликовано — появляется в разделе /news/. '
                'Скрыто — убирает с сайта не удаляя.'
            ),
        }),
        ('Обложка', {
            'fields': ('image', 'cover_preview', 'image_url'),
            'description': (
                'Загрузи фото обложки (рекомендуется 1200×630 px). '
                'Если нет — можно указать внешнюю ссылку. '
                'Обложка показывается в списке новостей и при публикации в Telegram/WhatsApp/соцсетях.'
            ),
        }),
        ('Текст новости', {
            'fields': ('excerpt', 'content'),
            'description': (
                '<b>Краткое описание</b> — 2-3 предложения для списка новостей.<br>'
                '<b>Текст</b> — полный текст. Форматирование: '
                '[жирный]...[/жирный] · [курсив]...[/курсив] · [заголовок]...[/заголовок] · '
                '[разделитель] · [ссылка:https://...] · [фото:1] (нумерация фото снизу)'
            ),
        }),
        ('Концерт / Событие', {
            'fields': ('is_event', 'event_date', 'event_place', 'ticket_url'),
            'classes': ('collapse',),
            'description': (
                'Заполни этот блок, если новость — анонс концерта. '
                '<b>Ссылка на билеты</b> откроется в новой вкладке — встраивание не используется, '
                'потому что большинство сайтов билетов блокируют встраивание.'
            ),
        }),
        ('Служебное', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    def cover_thumb(self, obj):
        url = obj.cover_url
        if url:
            return format_html(
                '<img src="{}" style="height:48px;width:80px;border-radius:6px;object-fit:cover">',
                url
            )
        return mark_safe(
            '<div style="height:48px;width:80px;border-radius:6px;background:#111;'
            'display:flex;align-items:center;justify-content:center;color:#555;font-size:1.1rem">📰</div>'
        )
    cover_thumb.short_description = ""

    def cover_preview(self, obj):
        url = obj.cover_url
        if url:
            return format_html(
                '<img src="{}" style="max-width:400px;max-height:200px;border-radius:8px;object-fit:cover;margin-top:6px">',
                url
            )
        return "—"
    cover_preview.short_description = "Превью обложки"

    def status_badge(self, obj):
        colors = {
            'draft':     ('#555', '#222', '✏️ Черновик'),
            'published': ('#1a7a1a', '#0d2e0d', '✅ Опубликовано'),
            'hidden':    ('#7a4a00', '#2e1c00', '🙈 Скрыто'),
        }
        bg, border, label = colors.get(obj.status, ('#555', '#222', obj.status))
        return format_html(
            '<span style="background:{};border:1px solid {};color:#ddd;'
            'padding:2px 8px;border-radius:12px;font-size:0.78rem;white-space:nowrap">{}</span>',
            bg, border, label
        )
    status_badge.short_description = "Статус"

    def save_model(self, request, obj, form, change):
        if obj.status == 'published' and not obj.published_at:
            from django.utils import timezone
            obj.published_at = timezone.now()
        super().save_model(request, obj, form, change)

from django.contrib import admin
from django.templatetags.static import static
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline
from unfold.admin import ModelAdmin as UnfoldModelAdmin, TabularInline as UnfoldTabularInline
from auditlog.registry import auditlog
from .models import (EnsembleMember, MemberPhoto, Song,
                     Photo, Book, ArchiveDocument, ArchivePhoto, TimelineEvent, HistoryReference)

auditlog.register(EnsembleMember)
auditlog.register(Song)
auditlog.register(Photo)
auditlog.register(Book)
auditlog.register(ArchiveDocument)
auditlog.register(TimelineEvent)

@admin.register(HistoryReference)
class HistoryReferenceAdmin(UnfoldModelAdmin):
    list_display = ('chapter', 'section', 'document', 'order')
    list_filter = ('chapter', 'section')
    search_fields = ('document__title', 'document__author')
    autocomplete_fields = ('document',)

class UnfoldTranslationAdmin(UnfoldModelAdmin, TranslationAdmin):
    pass

class UnfoldTranslationTabularInline(UnfoldTabularInline, TranslationTabularInline):
    pass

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
            'fields': ('photo', 'photo_hero'),
            'description': (
                'Главное фото — карточка участника. '
                'Фото-герой — фон страницы участника (широкое).'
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
        url = obj.photo.url if obj.photo else static('core/img/anonymous-avatar.jpg')
        return format_html(
            '<img src="{}" style="height:44px;width:44px;border-radius:50%;object-fit:cover;object-position:top">',
            url
        )
    thumb.short_description = ""

@admin.register(Song)
class SongAdmin(UnfoldTranslationAdmin):
    list_display  = ('title', 'author', 'year', 'is_featured', 'duration')
    list_editable = ('is_featured',)
    list_filter   = ('is_featured',)
    search_fields = ('title', 'author')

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

@admin.register(Book)
class BookAdmin(UnfoldTranslationAdmin):
    list_display  = ('thumb', 'title', 'author', 'year', 'excerpts_count')
    search_fields = ('title', 'author')

    def thumb(self, obj):
        if obj.cover:
            return format_html(
                '<img src="{}" style="height:44px;width:44px;border-radius:6px;object-fit:cover">',
                obj.cover.url
            )
        return '📖'
    thumb.short_description = ""

    def excerpts_count(self, obj):
        return obj.excerpts.count()
    excerpts_count.short_description = "Отрывков"

@admin.register(ArchiveDocument)
class ArchiveDocumentAdmin(UnfoldTranslationAdmin):
    list_display   = ('thumb', 'title', 'author', 'doc_type', 'year', 'source', 'photos_count')
    list_filter    = ('doc_type', 'year', 'book')
    search_fields  = ('title', 'author', 'source')
    date_hierarchy = 'pub_date'
    autocomplete_fields = ('book',)

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'author', 'doc_type', 'source', 'pub_date', 'year')
        }),
        ('Книга', {
            'fields': ('book', 'pages'),
            'description': 'Для отрывков из книги: обложка книги показывается над текстом вместе со страницами.'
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


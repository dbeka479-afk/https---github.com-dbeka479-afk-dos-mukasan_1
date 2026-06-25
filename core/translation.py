from modeltranslation.translator import register, TranslationOptions
from .models import (
    EnsembleMember, MemberPhoto, Album, AlbumPhoto,
    Song, Photo, ArchiveDocument, ArchivePhoto, TimelineEvent,
    News, NewsPhoto,
)


@register(EnsembleMember)
class EnsembleMemberTranslation(TranslationOptions):
    fields = ('name', 'nickname', 'role', 'bio_short', 'bio_full',
              'achievements', 'birth_place', 'years_in_ensemble')
    required_languages = ('ru',)


@register(MemberPhoto)
class MemberPhotoTranslation(TranslationOptions):
    fields = ('caption',)
    required_languages = ('ru',)


@register(Album)
class AlbumTranslation(TranslationOptions):
    fields = ('title', 'description')
    required_languages = ('ru',)


@register(AlbumPhoto)
class AlbumPhotoTranslation(TranslationOptions):
    fields = ('caption',)
    required_languages = ('ru',)


@register(Song)
class SongTranslation(TranslationOptions):
    fields = ('title', 'description')
    required_languages = ('ru',)


@register(Photo)
class PhotoTranslation(TranslationOptions):
    fields = ('title', 'description')
    required_languages = ('ru',)


@register(ArchiveDocument)
class ArchiveDocumentTranslation(TranslationOptions):
    fields = ('title', 'description', 'source')
    required_languages = ('ru',)


@register(ArchivePhoto)
class ArchivePhotoTranslation(TranslationOptions):
    fields = ('caption',)
    required_languages = ('ru',)


@register(TimelineEvent)
class TimelineEventTranslation(TranslationOptions):
    fields = ('title', 'description')
    required_languages = ('ru',)


@register(News)
class NewsTranslation(TranslationOptions):
    fields = ('title', 'excerpt', 'content', 'event_place')
    required_languages = ('ru',)


@register(NewsPhoto)
class NewsPhotoTranslation(TranslationOptions):
    fields = ('caption',)
    required_languages = ('ru',)

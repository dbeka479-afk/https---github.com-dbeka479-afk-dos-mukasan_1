import json
import re
from html import escape as html_escape

from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET

from .models import Album, ArchiveDocument, EnsembleMember, Photo, Song, TimelineEvent


def home(request):
    context = {
        'featured_song': Song.objects.filter(is_featured=True).first(),
        'page_title': 'Дос-Мукасан — Легенда казахской музыки',
    }
    return render(request, 'core/home.html', context)


def history_birth(request):
    context = {
        'page_title': 'Рождение и становление ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_birth.html', context)


def history_idols(request):
    context = {
        'page_title': 'Кумиры молодежи 60-70-х | Дос-Мукасан',
    }
    return render(request, 'core/history_idols.html', context)


def history_prehistory(request):
    context = {
        'page_title': 'Предыстория ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_prehistory.html', context)


def history_recognition(request):
    context = {
        'page_title': 'Признание | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition.html', context)


def history_recognition_reviews(request):
    context = {
        'page_title': 'Смотры, конкурсы, фестивали | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition_reviews.html', context)


def history_recognition_concerts(request):
    context = {
        'page_title': 'Концерты | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition_concerts.html', context)


def history_recognition_lineup(request):
    context = {
        'page_title': 'Состав ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition_lineup.html', context)


def history_recognition_repertoire(request):
    context = {
        'page_title': 'Репертуар | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition_repertoire.html', context)


def history_glory(request):
    context = {
        'page_title': 'В зените славы | Дос-Мукасан',
    }
    return render(request, 'core/history_glory.html', context)


def history_choice(request):
    context = {
        'page_title': 'Сложный выбор | Дос-Мукасан',
    }
    return render(request, 'core/history_choice.html', context)


def history_phenomenon(request):
    context = {
        'page_title': 'Феномен ансамбля «Дос-Мукасан» | Дос-Мукасан',
    }
    return render(request, 'core/history_phenomenon.html', context)


def history_anniversaries(request):
    context = {
        'page_title': 'И снова вместе | Дос-Мукасан',
    }
    return render(request, 'core/history_anniversaries.html', context)


def members(request):
    all_members = EnsembleMember.objects.all()
    context = {
        'founding': all_members.filter(is_founding=True),
        'other_members': all_members.filter(is_founding=False),
        'all_members': all_members,
        'page_title': 'Участники | Дос-Мукасан',
    }
    return render(request, 'core/members.html', context)


def parse_formatted_text(text, photos):
    if not text:
        return []

    photos = list(photos)

    def process_inline(value):
        value = html_escape(value)
        value = re.sub(r'\[жирный\](.*?)\[/жирный\]', r'<strong>\1</strong>', value, flags=re.DOTALL | re.IGNORECASE)
        value = re.sub(r'\[курсив\](.*?)\[/курсив\]', r'<em>\1</em>', value, flags=re.DOTALL | re.IGNORECASE)
        value = value.replace('\n', '<br>')
        return value

    def paragraph_options(raw):
        raw = (raw or '').lower()
        mode = 'hang' if 'выступ' in raw else 'indent'
        line_height = '1.9'
        indent = '2em'

        line_match = re.search(r'(?:междустрочный|интервал|строка)\s*[:= ]\s*(\d+(?:[\.,]\d+)?)', raw)
        if line_match:
            value = float(line_match.group(1).replace(',', '.'))
            line_height = str(min(max(value, 1.0), 2.8))

        indent_match = re.search(r'(?:отступ|выступ)\s*[:= ]\s*(\d+(?:[\.,]\d+)?)(px|em|rem|%)?', raw)
        if indent_match:
            value = float(indent_match.group(1).replace(',', '.'))
            unit = indent_match.group(2) or 'em'
            limits = {'px': 120, 'em': 6, 'rem': 6, '%': 40}
            value = min(max(value, 0), limits.get(unit, 6))
            indent = f'{value:g}{unit}'

        return {'mode': mode, 'indent': indent, 'line_height': line_height}

    pattern = re.compile(
        r'\[фото:(\d+)(?:\s+(половина|маленький))?\]'
        r'|\[центр\](.*?)\[/центр\]'
        r'|\[заголовок\](.*?)\[/заголовок\]'
        r'|\[подзаголовок\](.*?)\[/подзаголовок\]'
        r'|\[разделитель\]'
        r'|\[ссылка:(https?://[^\]]+)\]'
        r'|\[по_ширине\](.*?)\[/по_ширине\]'
        r'|\[абзац(?::([^\]]+))?\](.*?)\[/абзац\]'
        r'|\[фото_с_текстом:(\d+)(?:\s+(половина|маленький))?\](.*?)\[/фото_с_текстом\]',
        re.DOTALL | re.IGNORECASE,
    )

    blocks = []
    last_end = 0

    for match in pattern.finditer(text):
        text_before = text[last_end:match.start()]
        if text_before.strip():
            blocks.append({
                'type': 'text',
                'content': process_inline(text_before.strip()),
            })

        g = match.groups()

        if g[0] is not None:
            idx = int(g[0]) - 1
            size = g[1] or 'full'
            if 0 <= idx < len(photos):
                blocks.append({
                    'type': 'photo',
                    'url': photos[idx].image.url,
                    'caption': photos[idx].caption,
                    'size': size,
                })
            else:
                blocks.append({'type': 'text', 'content': f'[Фото {idx + 1} не найдено]'})

        elif g[2] is not None:
            blocks.append({'type': 'center', 'content': process_inline(g[2].strip())})

        elif g[3] is not None:
            blocks.append({'type': 'heading', 'content': process_inline(g[3].strip())})

        elif g[4] is not None:
            blocks.append({'type': 'subheading', 'content': process_inline(g[4].strip())})

        elif match.group(0).lower() == '[разделитель]':
            blocks.append({'type': 'divider'})

        elif g[5] is not None:
            blocks.append({'type': 'link', 'url': g[5]})

        elif g[6] is not None:
            blocks.append({'type': 'justify', 'content': process_inline(g[6].strip())})

        elif g[7] is not None:
            opts = paragraph_options(g[7])
            blocks.append({
                'type': 'paragraph',
                'content': process_inline(g[8].strip()),
                **opts,
            })

        elif g[9] is not None:
            idx = int(g[9]) - 1
            size = g[10] or 'half'
            if 0 <= idx < len(photos):
                blocks.append({
                    'type': 'media_text',
                    'url': photos[idx].image.url,
                    'caption': photos[idx].caption,
                    'size': size,
                    'content': process_inline(g[11].strip()),
                })
            else:
                blocks.append({'type': 'text', 'content': f'[Фото {idx + 1} не найдено]'})

        last_end = match.end()

    remaining = text[last_end:].strip()
    if remaining:
        blocks.append({
            'type': 'text',
            'content': process_inline(remaining),
        })

    return blocks


def member_detail(request, pk):
    member = get_object_or_404(EnsembleMember, pk=pk)

    try:
        from .models import MemberPhoto
        photos = MemberPhoto.objects.filter(member=member)
    except Exception:
        photos = []

    content_blocks = parse_formatted_text(member.bio_full, photos)
    short_blocks   = parse_formatted_text(member.bio_short, [])
    photos_in_text = {b['url'] for b in content_blocks if b['type'] in ('photo', 'media_text')}
    remaining_photos = [p for p in photos if p.image.url not in photos_in_text]

    context = {
        'member': member,
        'photos': remaining_photos,
        'content_blocks': content_blocks,
        'short_blocks': short_blocks,
        'others': EnsembleMember.objects.exclude(pk=pk)[:4],
        'page_title': f'{member.name} | Дос-Мукасан',
    }
    return render(request, 'core/member_detail.html', context)


def gallery(request):
    category = request.GET.get('category', 'all')
    if category == 'video':
        items = Photo.objects.filter(media_type='youtube')
    elif category == 'all':
        items = Photo.objects.all()
    else:
        items = Photo.objects.filter(category=category)
    context = {
        'items': items,
        'categories': Photo.CATEGORIES,
        'active_category': category,
        'page_title': 'Фотоархив | Дос-Мукасан',
    }
    return render(request, 'core/gallery.html', context)


def music(request):
    albums = Album.objects.all().prefetch_related('songs', 'photos')
    songs = Song.objects.all().select_related('album')
    context = {
        'albums': albums,
        'songs': songs,
        'page_title': 'Музыка | Дос-Мукасан',
    }
    return render(request, 'core/music.html', context)


def album_detail(request, pk):
    album = get_object_or_404(Album, pk=pk)
    context = {
        'album': album,
        'songs': album.songs.all(),
        'photos': album.photos.all(),
        'page_title': f'{album.title} | Дос-Мукасан',
    }
    return render(request, 'core/album_detail.html', context)


def archive(request):
    search_query = request.GET.get('q', '').strip()
    period = request.GET.get('period', '')
    year_from = request.GET.get('year')
    year_to = request.GET.get('to')
    selected_year = request.GET.get('selected_year')
    doc_type = request.GET.get('type', 'all')
    sort = request.GET.get('sort', 'new')
    documents = ArchiveDocument.objects.all()

    if period and not year_from:
        if '-' in period:
            year_from, year_to = period.split('-', 1)
        else:
            year_from = period

    try:
        if year_from:
            year_from = int(year_from)
        if year_to:
            year_to = int(year_to)
        if selected_year:
            selected_year = int(selected_year)
    except ValueError:
        pass

    if selected_year:
        documents = documents.filter(year=selected_year)
    else:
        if year_from:
            documents = documents.filter(year__gte=year_from)
        if year_to:
            documents = documents.filter(year__lte=year_to)

    if doc_type != 'all':
        documents = documents.filter(doc_type=doc_type)

    if search_query:
        documents = documents.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(source__icontains=search_query)
        )

    if sort == 'old':
        documents = documents.order_by('year', 'id')
    elif sort == 'title':
        documents = documents.order_by('title')
    else:
        documents = documents.order_by('-year', '-id')

    years = ArchiveDocument.objects.exclude(year=None)
    if year_from:
        years = years.filter(year__gte=year_from)
    if year_to:
        years = years.filter(year__lte=year_to)
    all_years = years.values_list('year', flat=True).distinct().order_by('year')

    if selected_year:
        period_title = f'Материалы за {selected_year} год'
    elif year_from and year_to:
        period_title = f'{year_from} — {year_to}'
    elif year_from:
        period_title = f'С {year_from} года'
    else:
        period_title = 'Все материалы'

    context = {
        'documents': documents,
        'doc_types': ArchiveDocument.TYPES,
        'active_type': doc_type,
        'year_from': year_from,
        'year_to': year_to,
        'selected_year': selected_year,
        'search_query': search_query,
        'active_period': period,
        'sort': sort,
        'period_title': period_title,
        'all_years': all_years,
        'page_title': f'Архив · {period_title} | Дос-Мукасан',
    }
    # HTMX-запрос — возвращаем только блок результатов
    if request.headers.get('HX-Request'):
        return render(request, 'core/partials/archive_results.html', context)
    return render(request, 'core/archive.html', context)


def render_description_with_photos(doc):
    return parse_formatted_text(doc.description, doc.archive_photos.all())


def archive_detail(request, pk):
    doc = get_object_or_404(ArchiveDocument, pk=pk)
    related = ArchiveDocument.objects.filter(year=doc.year).exclude(pk=pk)[:4]
    content_blocks = render_description_with_photos(doc)
    photos_in_text = {b['url'] for b in content_blocks if b['type'] in ('photo', 'media_text')}
    remaining_photos = [p for p in doc.archive_photos.all() if p.image.url not in photos_in_text]
    context = {
        'doc': doc,
        'related': related,
        'content_blocks': content_blocks,
        'remaining_photos': remaining_photos,
        'page_title': f'{doc.title} | Архив Дос-Мукасан',
    }
    return render(request, 'core/archive_detail.html', context)


def dosym(request):
    context = {
        'member': EnsembleMember.objects.filter(is_featured=True).first(),
        'page_title': 'Досым Сулеев | Дос-Мукасан',
    }
    return render(request, 'core/dosym.html', context)


def contact(request):
    from django.contrib import messages
    success = False
    if request.method == 'POST':
        name    = request.POST.get('name', '').strip()
        email   = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            success = True
    context = {
        'page_title': 'Контакты | Дос-Мукасан',
        'success': success,
    }
    return render(request, 'core/contact.html', context)


def dashboard_callback(request, context):
    """Unfold admin dashboard — статистика по контенту сайта."""
    from auditlog.models import LogEntry
    context.update({
        'members_count':  EnsembleMember.objects.count(),
        'albums_count':   Album.objects.count(),
        'songs_count':    Song.objects.count(),
        'photos_count':   Photo.objects.count(),
        'archive_count':  ArchiveDocument.objects.count(),
        'timeline_count': TimelineEvent.objects.count(),
        'recent_log':     LogEntry.objects.select_related('actor', 'content_type')
                                         .order_by('-timestamp')[:10],
        'site_links': [
            {'title': 'Главная',   'url': '/'},
            {'title': 'Кумиры молодежи 60-70-х', 'url': '/about/kumiry-molodezhi/'},
            {'title': 'Участники', 'url': '/members/'},
            {'title': 'Музыка',    'url': '/music/'},
            {'title': 'Фотоархив', 'url': '/gallery/'},
            {'title': 'Архив',     'url': '/archive/'},
            {'title': 'Контакты',  'url': '/contact/'},
        ],
    })
    return context


@require_GET
def archive_autocomplete(request):
    q = request.GET.get('q', '').strip()
    if len(q) < 1:
        return JsonResponse([], safe=False)
    results = (
        ArchiveDocument.objects
        .filter(Q(title__icontains=q) | Q(source__icontains=q))
        .values('id', 'title', 'year', 'doc_type')[:8]
    )
    data = [
        {
            'id': r['id'],
            'title': r['title'],
            'year': r['year'],
            'type': r['doc_type'],
        }
        for r in results
    ]
    return JsonResponse(data, safe=False)

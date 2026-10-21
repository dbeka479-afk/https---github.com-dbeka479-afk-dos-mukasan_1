import polib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


TRANSLATIONS = {
    'kk': {
        'Приветственное слово основателя проекта': 'Жоба негізін қалаушының алғы сөзі',
        'Рада приветствовать Вас на официальном сайте «Феномен ансамбля „Дос-Мукасан“», сердцем которого является цифровой архив. Он содержит уникальные подлинные материалы об ансамбле, опубликованные в СМИ, прессе, в архивных статьях и публикациях, которые бережно собирались на протяжении десятилетий.': 'Сіздерді «Дос-Мұқасан ансамблінің феномені» атты ресми сайтта қарсы алуға қуаныштымын. Сайттың өзегі — цифрлық мұрағат. Онда ансамбль туралы бұқаралық ақпарат құралдарында, баспасөзде, мұрағаттық мақалалар мен жарияланымдарда жарық көрген, ондаған жылдар бойы ұқыппен жиналған бірегей түпнұсқа материалдар сақталған.',
        'На основе этих фундаментальных данных пошагово воссоздана подлинная история создания, становления и развития ансамбля. Всё сказанное на сайте имеет строгую доказательную основу и подтверждено историческими источниками.': 'Осы іргелі деректер негізінде ансамбльдің құрылуы, қалыптасуы мен дамуының шынайы тарихы кезең-кезеңімен қайта қалпына келтірілді. Сайтта айтылғанның бәрі нақты дәлелдерге негізделген және тарихи дереккөздермен расталған.',
        'С уважением,': 'Құрметпен,',
        'автор и руководитель проекта, профессор кафедры физики КазНИТУ им. К. И. Сатпаева': 'жобаның авторы және жетекшісі, Қ. И. Сәтбаев атындағы ҚазҰТЗУ физика кафедрасының профессоры',
        'Сулеева Людмила Байдабековна': 'Сүлеева Людмила Байдабекқызы',
        'Автор идеи и контента': 'Идея мен мазмұн авторы',
        'Разработчики': 'Әзірлеушілер',
        'Copyright © %(year)s Дос-Мұқасан. Все права защищены.': 'Copyright © %(year)s Дос-Мұқасан. Барлық құқықтар қорғалған.',
        'История ансамбля — в словах современников.': 'Ансамбль тарихы — замандастарының сөзімен.',
        'Нажмите на название, чтобы открыть материал.': 'Материалды ашу үшін атауын басыңыз.',
        'Электронный архив': 'Электрондық мұрағат',
        'Электронный архив · %(period)s': 'Электрондық мұрағат · %(period)s',
        '%(title)s | Электронный архив Дос-Мукасан': '%(title)s | Дос-Мұқасан электрондық мұрағаты',
        'Электронный архив ансамбля «Дос-Мұқасан»: статьи, газетные публикации, воспоминания и награды.': '«Дос-Мұқасан» ансамблінің электрондық мұрағаты: мақалалар, газет жарияланымдары, естеліктер және марапаттар.',
        'Электронный архив ансамбля «Дос-Мұқасан».': '«Дос-Мұқасан» ансамблінің электрондық мұрағаты.',
        'Материалы к разделу': 'Бөлімге қатысты материалдар',
        'Источник %(number)s: %(title)s': '%(number)s-дереккөз: %(title)s',
        'Название или автор': 'Атауы немесе авторы',
        'Автор не указан': 'Авторы көрсетілмеген',
        'Отдельная страница': 'Жеке бет',
        'Свернуть': 'Жинау',
        'Попробуйте другое название или измените фильтры.': 'Басқа атауды енгізіңіз немесе сүзгілерді өзгертіңіз.',
        'Фильтры материалов': 'Материалдар сүзгілері',
        'Ансамбль «Дос-Мұқасан»': '«Дос-Мұқасан» ансамблі',
        'настоящее время': 'қазіргі уақыт',
        'Найти': 'Іздеу',
        'Нажмите на название, чтобы открыть или свернуть материал.': 'Материалды ашу немесе жинау үшін атауын басыңыз.',
        'Загружаем материал…': 'Материал жүктелуде…',
        'Не удалось загрузить материал. Попробуйте ещё раз.': 'Материалды жүктеу мүмкін болмады. Қайталап көріңіз.',
        'Повторить': 'Қайталау',
        'Смотреть статьи': 'Мақалаларды қарау',
        'Главная':           'Басты бет',
        'Страницы истории': 'Тарих беттері',
        'Рождение и становление ансамбля': 'Ансамбльдің тууы мен қалыптасуы',
        '← Страницы истории': '← Тарих беттері',
        'Участники':         'Мүшелер',
        'Архив':             'Мұрағат',
        'Музыка':            'Музыка',
        'Галерея':           'Галерея',
        'Меню':              'Мәзір',
        'Навигация':         'Навигация',
        'Соцсети':           'Әлеуметтік желілер',
        'О проекте':         'Жоба туралы',
        'История ансамбля':  'Ансамбль тарихы',
        'Досым Сулеев':      'Досым Сүлеев',
        'Голос эпохи. Душа народа.': 'Дәуір дауысы. Халық жаны.',
        '1967 — настоящее время': '1967 — қазіргі уақыт',
        'Цифровой музей-архив создан студентом университета в рамках конкурсного проекта. Будущий официальный сайт ансамбля.':
            'Сандық мұражай-мұрағат университет студенті тарапынан байқау жобасы аясында жасалған. Ансамбльдің болашақ ресми сайты.',
        '© 2026 Дос-Мукасан · Цифровой музей-архив · Алматы, Казахстан':
            '© 2026 Дос-Мұқасан · Сандық мұражай-мұрағат · Алматы, Қазақстан',
    },
    'en': {
        'Приветственное слово основателя проекта': 'A welcome from the project founder',
        'Рада приветствовать Вас на официальном сайте «Феномен ансамбля „Дос-Мукасан“», сердцем которого является цифровой архив. Он содержит уникальные подлинные материалы об ансамбле, опубликованные в СМИ, прессе, в архивных статьях и публикациях, которые бережно собирались на протяжении десятилетий.': 'I am delighted to welcome you to the official website “The Phenomenon of the Dos-Mukasan Ensemble”, with a digital archive at its heart. It contains unique, authentic materials about the ensemble from the media, the press, archival articles and publications, carefully collected over decades.',
        'На основе этих фундаментальных данных пошагово воссоздана подлинная история создания, становления и развития ансамбля. Всё сказанное на сайте имеет строгую доказательную основу и подтверждено историческими источниками.': 'Drawing on these foundational records, the authentic history of the ensemble’s creation, formation and development has been reconstructed step by step. Everything presented on this website is firmly grounded in evidence and supported by historical sources.',
        'С уважением,': 'With respect,',
        'автор и руководитель проекта, профессор кафедры физики КазНИТУ им. К. И. Сатпаева': 'Project author and director, Professor in the Department of Physics at K. I. Satpayev Kazakh National Research Technical University',
        'Сулеева Людмила Байдабековна': 'Lyudmila Baidabekovna Suleeva',
        'Автор идеи и контента': 'Idea and content author',
        'Разработчики': 'Developers',
        'Copyright © %(year)s Дос-Мұқасан. Все права защищены.': 'Copyright © %(year)s Dos-Mukasan. All rights reserved.',
        'История ансамбля — в словах современников.': 'The ensemble’s story — in the words of its contemporaries.',
        'Нажмите на название, чтобы открыть материал.': 'Select a title to open the material.',
        'Электронный архив': 'Electronic Archive',
        'Электронный архив · %(period)s': 'Electronic Archive · %(period)s',
        '%(title)s | Электронный архив Дос-Мукасан': '%(title)s | Dos-Mukasan Electronic Archive',
        'Электронный архив ансамбля «Дос-Мұқасан»: статьи, газетные публикации, воспоминания и награды.': 'The Dos-Mukasan electronic archive: articles, newspaper publications, memories and awards.',
        'Электронный архив ансамбля «Дос-Мұқасан».': 'The Dos-Mukasan electronic archive.',
        'Материалы к разделу': 'Related archive materials',
        'Источник %(number)s: %(title)s': 'Source %(number)s: %(title)s',
        'Название или автор': 'Title or author',
        'Автор не указан': 'Author not specified',
        'Отдельная страница': 'Separate page',
        'Свернуть': 'Collapse',
        'Попробуйте другое название или измените фильтры.': 'Try another title or change the filters.',
        'Фильтры материалов': 'Material filters',
        'Ансамбль «Дос-Мұқасан»': 'The Dos-Mukasan ensemble',
        'настоящее время': 'present',
        'Найти': 'Search',
        'Нажмите на название, чтобы открыть или свернуть материал.': 'Select a title to expand or collapse the material.',
        'Загружаем материал…': 'Loading material…',
        'Не удалось загрузить материал. Попробуйте ещё раз.': 'Could not load this material. Please try again.',
        'Повторить': 'Try again',
        'Смотреть статьи': 'Browse articles',
        'Главная':           'Home',
        'Страницы истории': 'History Pages',
        'Рождение и становление ансамбля': 'Birth and Formation of the Ensemble',
        '← Страницы истории': '← History Pages',
        'Участники':         'Members',
        'Архив':             'Archive',
        'Музыка':            'Music',
        'Галерея':           'Gallery',
        'Меню':              'Menu',
        'Навигация':         'Navigation',
        'Соцсети':           'Social Media',
        'О проекте':         'About',
        'История ансамбля':  'Ensemble History',
        'Досым Сулеев':      'Dosym Suleev',
        'Голос эпохи. Душа народа.': 'Voice of the Era. Soul of the People.',
        '1967 — настоящее время': '1967 — present',
        'Цифровой музей-архив создан студентом университета в рамках конкурсного проекта. Будущий официальный сайт ансамбля.':
            'Digital museum-archive created by a university student as a competition project. Future official website of the ensemble.',
        '© 2026 Дос-Мукасан · Цифровой музей-архив · Алматы, Казахстан':
            '© 2026 Dos-Mukasan · Digital museum-archive · Almaty, Kazakhstan',
    },
}


def create_po(lang, messages):
    locale_dir = BASE_DIR / 'locale' / lang / 'LC_MESSAGES'
    locale_dir.mkdir(parents=True, exist_ok=True)

    po_path = locale_dir / 'django.po'
    po = polib.pofile(str(po_path)) if po_path.exists() else polib.POFile()
    po.metadata.update({
        'Project-Id-Version': 'dos-mukasan 1.0',
        'Content-Type': 'text/plain; charset=utf-8',
        'Content-Transfer-Encoding': '8bit',
        'Language': lang,
        'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    })
    for msgid, msgstr in messages.items():
        entry = po.find(msgid)
        if entry is None:
            po.append(polib.POEntry(msgid=msgid, msgstr=msgstr))
        elif not entry.msgstr:
            entry.msgstr = msgstr

    po.save(str(locale_dir / 'django.po'))
    po.save_as_mofile(str(locale_dir / 'django.mo'))
    print(f"OK  locale/{lang}/LC_MESSAGES/django.po  ({len(po)} entries)")


def create_ru_empty():
    locale_dir = BASE_DIR / 'locale' / 'ru' / 'LC_MESSAGES'
    locale_dir.mkdir(parents=True, exist_ok=True)
    po = polib.POFile()
    po.metadata = {
        'Project-Id-Version': 'dos-mukasan 1.0',
        'Content-Type': 'text/plain; charset=utf-8',
        'Content-Transfer-Encoding': '8bit',
        'Language': 'ru',
    }
    po.save(str(locale_dir / 'django.po'))
    po.save_as_mofile(str(locale_dir / 'django.mo'))
    print("OK  locale/ru/LC_MESSAGES/django.po  (empty — Russian is default, falls back to msgid)")


if __name__ == '__main__':
    for lang, messages in TRANSLATIONS.items():
        create_po(lang, messages)
    create_ru_empty()
    print("\nDone. Restart the Django server to pick up the new .mo files.")

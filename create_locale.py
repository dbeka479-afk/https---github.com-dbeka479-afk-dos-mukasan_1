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
        'Цифровой музей-архив создан студентами Satbayev University.':
            'Цифрлық мұражай-мұрағатты Satbayev University студенттері жасаған.',
        'Фильтры': 'Сүзгілер',
        '© 2026 Дос-Мукасан · Цифровой музей-архив · Алматы, Казахстан':
            '© 2026 Дос-Мұқасан · Сандық мұражай-мұрағат · Алматы, Қазақстан',
        'Спустя годы, отмечая заслуги ансамбля, его назвали «Легендой казахстанской эстрады», зажгли «Звезду Дос-Мукасана» на аллее звёзд в Караганде, при жизни увековечили в скульптурных композициях в Павлодаре (2008&nbsp;г.), в Атырау (2017&nbsp;г.) и в Алматы (2026&nbsp;г.).': 'Жылдар өте ансамбльдің еңбегі бағаланып, «Қазақстан эстрадасының аңызы» атанды. Қарағандының жұлдыздар аллеясында «Дос-Мұқасан жұлдызы» жағылды, ал Павлодарда (2008&nbsp;ж.), Атырауда (2017&nbsp;ж.) және Алматыда (2026&nbsp;ж.) музыканттардың көзі тірісінде мүсіндік композициялар орнатылды.',
        'Публикации': 'Жарияланымдар',
        'Публикации · %(period)s': 'Жарияланымдар · %(period)s',
        '%(title)s | Публикации · Дос-Мукасан': '%(title)s | Жарияланымдар · Дос-Мұқасан',
        'Добро пожаловать на официальный сайт ансамбля «Дос-Мукасан»!': '«Дос-Мұқасан» ансамблінің ресми сайтына қош келдіңіздер!',
        'Этот проект создан для сохранения истории, творческого наследия ансамбля и памяти о людях, стоявших у его истоков.': 'Бұл жоба ансамбльдің тарихы мен шығармашылық мұрасын, оның бастауында тұрған адамдар туралы естелікті сақтау үшін жасалды.',
        'В основе сайта — бережно собранный уникальный архив публикаций об ансамбле. Газетные и журнальные статьи, интервью и другие материалы пошагово воссоздают документальную летопись «Дос-Мукасана».': 'Сайттың негізінде ансамбль туралы ұқыппен жиналған бірегей жарияланымдар мұрағаты жатыр. Газет пен журнал мақалалары, сұхбаттар және басқа да материалдар «Дос-Мұқасанның» деректі шежіресін кезең-кезеңімен қайта жаңғыртады.',
        'Историческое повествование сопровождается ссылками на первоисточники. Это позволяет обратиться к оригинальным публикациям, познакомиться с подробностями и составить собственное представление о событиях.': 'Тарихи баяндау түпнұсқа дереккөздерге сілтемелермен толықтырылған. Бұл түпнұсқа жарияланымдарға жүгініп, оқиғалардың егжей-тегжейімен танысуға және олар туралы өз көзқарасыңызды қалыптастыруға мүмкіндік береді.',
        'Сайт объединяет тех, кому дорога музыка «Дос-Мукасана», и тех, кто только открывает для себя ансамбль. Здесь прошлое обретает голоса и лица, а творческое наследие ансамбля становится ближе новым поколениям.': 'Сайт «Дос-Мұқасанның» музыкасын қадірлейтіндерді де, ансамбльді жаңадан танып жүргендерді де біріктіреді. Мұнда өткен шақ дауыс пен бейнеге ие болып, ансамбльдің шығармашылық мұрасы жаңа ұрпаққа жақындай түседі.',
        'Автор и руководитель проекта,': 'Жобаның авторы және жетекшісі,',
        'профессор кафедры физики КазНИТУ им.&nbsp;К.&nbsp;И.&nbsp;Сатпаева': 'Қ. И. Сәтбаев атындағы ҚазҰТЗУ физика кафедрасының профессоры',
        'Предисловие': 'Алғы сөз',
        'Слишком много запросов. Попробуйте позже.': 'Сұраныстар тым көп. Кейінірек қайталап көріңіз.',
        'Вернуться на сайт': 'Сайтқа оралу',
        'Забыли пароль?': 'Құпиясөзді ұмыттыңыз ба?',
        'Вход временно закрыт': 'Кіру уақытша жабық',
        'С вашего адреса было слишком много неудачных попыток входа. Попробуйте снова через час.': 'Сіздің мекенжайыңыздан сәтсіз кіру әрекеттері тым көп болды. Бір сағаттан кейін қайталап көріңіз.',
        'Файл слишком большой: %(size).1f МБ. Допустимо не больше %(limit)d МБ.': 'Файл тым үлкен: %(size).1f МБ. %(limit)d МБ-тан аспауы керек.',
        'Это не аудиофайл: содержимое не похоже на MP3, OGG, WAV, FLAC или M4A.': 'Бұл аудиофайл емес: мазмұны MP3, OGG, WAV, FLAC немесе M4A форматына ұқсамайды.',
        'Это не PDF-файл: содержимое не начинается как PDF.': 'Бұл PDF файл емес: мазмұны PDF ретінде басталмайды.',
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
        'Цифровой музей-архив создан студентами Satbayev University.':
            'This digital museum and archive was created by students of Satbayev University.',
        'Фильтры': 'Filters',
        '© 2026 Дос-Мукасан · Цифровой музей-архив · Алматы, Казахстан':
            '© 2026 Dos-Mukasan · Digital museum-archive · Almaty, Kazakhstan',
        'Спустя годы, отмечая заслуги ансамбля, его назвали «Легендой казахстанской эстрады», зажгли «Звезду Дос-Мукасана» на аллее звёзд в Караганде, при жизни увековечили в скульптурных композициях в Павлодаре (2008&nbsp;г.), в Атырау (2017&nbsp;г.) и в Алматы (2026&nbsp;г.).': "Years later, its achievements earned it the title “Legend of Kazakhstan's Popular Music”. A Dos-Mukasan star was unveiled on Karaganda's Avenue of Stars, and sculptures in Pavlodar (2008), Atyrau (2017) and Almaty (2026) honoured the musicians during their lifetimes.",
        'Публикации': 'Publications',
        'Публикации · %(period)s': 'Publications · %(period)s',
        '%(title)s | Публикации · Дос-Мукасан': '%(title)s | Publications · Dos-Mukasan',
        'Добро пожаловать на официальный сайт ансамбля «Дос-Мукасан»!': 'Welcome to the official website of the Dos-Mukasan ensemble!',
        'Этот проект создан для сохранения истории, творческого наследия ансамбля и памяти о людях, стоявших у его истоков.': 'This project was created to preserve the history and creative legacy of the ensemble and the memory of the people who stood at its origins.',
        'В основе сайта — бережно собранный уникальный архив публикаций об ансамбле. Газетные и журнальные статьи, интервью и другие материалы пошагово воссоздают документальную летопись «Дос-Мукасана».': 'The site is built on a carefully assembled, unique archive of publications about the ensemble. Newspaper and magazine articles, interviews and other materials recreate the documentary chronicle of Dos-Mukasan step by step.',
        'Историческое повествование сопровождается ссылками на первоисточники. Это позволяет обратиться к оригинальным публикациям, познакомиться с подробностями и составить собственное представление о событиях.': 'The historical narrative is accompanied by references to primary sources. They let you turn to the original publications, learn the details and form your own view of the events.',
        'Сайт объединяет тех, кому дорога музыка «Дос-Мукасана», и тех, кто только открывает для себя ансамбль. Здесь прошлое обретает голоса и лица, а творческое наследие ансамбля становится ближе новым поколениям.': "The site brings together those who cherish the music of Dos-Mukasan and those who are only discovering the ensemble. Here the past gains voices and faces, and the ensemble's creative legacy comes closer to new generations.",
        'Автор и руководитель проекта,': 'Author and head of the project,',
        'профессор кафедры физики КазНИТУ им.&nbsp;К.&nbsp;И.&nbsp;Сатпаева': 'Professor of the Department of Physics, K. I. Satpayev Kazakh National Research Technical University',
        'Предисловие': 'Preface',
        'Слишком много запросов. Попробуйте позже.': 'Too many requests. Please try again later.',
        'Вернуться на сайт': 'Back to the site',
        'Забыли пароль?': 'Forgot your password?',
        'Вход временно закрыт': 'Sign-in is temporarily closed',
        'С вашего адреса было слишком много неудачных попыток входа. Попробуйте снова через час.': 'There were too many failed sign-in attempts from your address. Please try again in an hour.',
        'Файл слишком большой: %(size).1f МБ. Допустимо не больше %(limit)d МБ.': 'The file is too large: %(size).1f MB. The limit is %(limit)d MB.',
        'Это не аудиофайл: содержимое не похоже на MP3, OGG, WAV, FLAC или M4A.': 'This is not an audio file: the content does not look like MP3, OGG, WAV, FLAC or M4A.',
        'Это не PDF-файл: содержимое не начинается как PDF.': 'This is not a PDF file: the content does not start like a PDF.',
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

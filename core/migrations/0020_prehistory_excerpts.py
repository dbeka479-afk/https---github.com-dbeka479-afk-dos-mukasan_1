from django.db import migrations


# Original excerpt pages: ?p=1793 and ?p=1802, retrieved 2026-10-25.
DOCUMENTS = [{'source_id': 1793,
  'fields': {'doc_type': 'article',
             'year': None,
             'pub_date': None,
             'source_ru': 'М. С. Абдихалык. «Как прекрасен этот мир!». Воспоминания друзей и соратников',
             'source_kk': 'М. С. Әбдіхалық. «Қандай ғажап бұл әлем!» Достары мен серіктестерінің естеліктері',
             'source_en': 'M. S. Abdikhalyk. What a Wonderful World! Recollections of friends and colleagues',
             'title_ru': '«О настоящем друге» (отрывок)',
             'author_ru': 'М. Молдабеков',
             'description_ru': 'Время, как известно, расставляет все по своим местам. В этом смысле прошло '
                               'достаточно времени, чтобы с уверенностью можно было сказать – наша дружба '
                               'проверена временем.\n'
                               '\n'
                               'А познакомились мы в период между юностью школьной и юностью студенческой, '
                               'когда только были зачислены в число студентов факультета автоматики и '
                               'вычислительной техники Казахского политехнического института. Как '
                               'иногородние студенты, в конце августа 1965 года, мы стали заселяться в '
                               'общежитие №1 по улице Сатпаева 22А. Я знакомился со своими будущими '
                               'однокурсниками и выбирал, с кем бы лучше поселиться в одной комнате '
                               'общежития.\n'
                               '\n'
                               'Не могу до сих пор ясно объяснить, почему меня интуитивно потянуло к двум '
                               'симпатичным юношам, которые привлекли мое внимание. Они держались вместе и '
                               'явно хорошо знали друг друга. Было видно, что они не новички в вопросе '
                               'поселения в общежитии, поскольку жили в нем, будучи абитуриентами. Я подошел '
                               'к ним, мы познакомились, завязался дружеский разговор и они предложили мне '
                               'поселиться с ними в одной комнате. Я с удовольствием принял их предложение – '
                               'это были Досым Сулеев и Мурат Кусаинов.\n'
                               '\n'
                               'Я глубоко благодарен Богу за то, что он подарил мне таких друзей. Возможно, '
                               'судьба моя сложилась бы иначе, если бы я не подружился с ними. А первый '
                               'назвал себя просто Досом и мы, его друзья, и сейчас зовем его так.\n'
                               '\n'
                               'Мейрбек Молдабеков,\n'
                               '\n'
                               'один из основателей ансамбля «Дос-Мукасан»,\n'
                               '\n'
                               'д.т.н., профессор, академик НАН РК и НИА РК',
             'title_kk': 'Шынайы дос туралы (үзінді)',
             'author_kk': 'М. Молдабеков',
             'description_kk': 'Уақыт бәрін өз орнына қоятыны белгілі. Достығымыз уақыт сынынан өтті деп '
                               'сеніммен айтуға жеткілікті уақыт өтті.\n'
                               '\n'
                               'Біз мектептегі жастық шақ пен студенттік өмірдің аралығында, Қазақ '
                               'политехникалық институтының автоматика және есептеу техникасы факультетіне '
                               'енді ғана қабылданған кезде таныстық. Басқа қалалардан келген студенттер '
                               'ретінде 1965 жылғы тамыздың соңында Сәтбаев көшесі, 22А мекенжайындағы №1 '
                               'жатақханаға орналаса бастадық. Мен болашақ курстастарыммен танысып, бір '
                               'бөлмеде кімдермен тұрғаным дұрыс болатынын ойлап жүрдім.\n'
                               '\n'
                               'Неліктен назарымды аударған екі сүйкімді жігітке ішім тарта кеткенін әлі '
                               'күнге дейін анық түсіндіре алмаймын. Екеуі бірге жүретін, бірін-бірі жақсы '
                               'білетіні көрініп тұрды. Талапкер кездерінде осы жатақханада тұрғандықтан, '
                               'мұнда орналасудың жай-жапсарын да білетіні байқалды. Мен оларға жақындадым, '
                               'танысып, достық әңгімеміз жарасты. Олар мені өздерімен бірге бір бөлмеде '
                               'тұруға шақырды. Мен қуана келістім. Бұлар Досым Сүлеев пен Мұрат Құсайынов '
                               'еді.\n'
                               '\n'
                               'Маған осындай достар сыйлағаны үшін Құдайға шексіз ризамын. Олармен дос '
                               'болмасам, тағдырым басқаша қалыптасар ма еді. Ал алғашқысы өзін жай ғана Дос '
                               'деп таныстырған болатын. Біз, достары, оны әлі де солай атаймыз.\n'
                               '\n'
                               'Мейірбек Молдабеков,\n'
                               '«Дос-Мұқасан» ансамблін құрушылардың бірі,\n'
                               'техника ғылымдарының докторы, профессор, ҚР ҰҒА және ҚР Ұлттық инженерлік '
                               'академиясының академигі.',
             'title_en': 'About a True Friend (excerpt)',
             'author_en': 'M. Moldabekov',
             'description_en': 'Time, as we know, puts everything in its place. Enough time has passed for '
                               'me to say with confidence that our friendship has stood the test of time.\n'
                               '\n'
                               'We met in the interval between our school years and our student years, just '
                               'after we had enrolled in the Faculty of Automation and Computer Engineering '
                               'at the Kazakh Polytechnic Institute. As students from out of town, in late '
                               'August 1965 we began moving into Dormitory No. 1 at 22A Satpayev Street. I '
                               'was getting to know my future classmates and choosing whom I would like to '
                               'share a room with.\n'
                               '\n'
                               'I still cannot clearly explain why I felt instinctively drawn to two '
                               'pleasant young men who caught my attention. They kept together and obviously '
                               'knew each other well. It was clear that they were familiar with the '
                               'dormitory, having lived there while applying to the institute. I approached '
                               'them, we introduced ourselves and began a friendly conversation, and they '
                               'invited me to share their room. I gladly accepted. They were Dosym Suleev '
                               'and Murat Kusainov.\n'
                               '\n'
                               'I am deeply grateful to God for giving me such friends. Perhaps my life '
                               'would have turned out differently if I had not become friends with them. The '
                               'first introduced himself simply as Dos, and that is what we, his friends, '
                               'still call him.\n'
                               '\n'
                               'Meirbek Moldabekov,\n'
                               'one of the founders of Dos-Mukasan,\n'
                               'Doctor of Technical Sciences, Professor, Academician of the National Academy '
                               'of Sciences and the National Engineering Academy of the Republic of '
                               'Kazakhstan.'}},
 {'source_id': 1802,
  'fields': {'doc_type': 'newspaper',
             'year': 1995,
             'pub_date': '1995-06-30',
             'source_ru': 'Экспресс',
             'source_kk': 'Экспресс',
             'source_en': 'Express',
             'title_ru': '«Покидая «Дос-Мукасан», я плакал…» (отрывок)',
             'author_ru': 'Г. Шимырбаева',
             'description_ru': '[фото:1 маленький]\n'
                               '\n'
                               '– Никакой идеи создания ансамбля не было. Просто в один прекрасный день '
                               '(если быть точным, то первого сентября 1966 года) мы, студенты-второкурсники '
                               'факультета автоматики, вернулись после каникул в общежитие. Вечером нас, '
                               'четверых друзей – меня, Мурата Кусаинова, Хамита Санбаева и Мейрбека '
                               'Молдабекова – пригласили в гости сокурсницы из соседней комнаты. Для них мы '
                               'и пели под аккомпанемент гитары. Я, как самый образованный (музыкальная '
                               'школа по классу баяна), предложил делиться на голоса: вышло необычно и '
                               'красиво. Девушкам понравилось. Стали приглашать в другие комнаты, на вечера '
                               'в своем общежитии, в соседнем. Слух о том, что у “автоматчиков” появился '
                               'свой ансамбль, распространился быстро.\n'
                               '\n'
                               'Хамит Санбаев – он был секретарем комсомольской организации факультета – '
                               'организовал выход на плодоовощную базу. На заработанные деньги купили '
                               'музыкальные инструменты. Я играл на саксофоне, остальные – на гитарах, а '
                               'ударником мы пригласили Сашу Литвинова с горного факультета.\n'
                               '\n'
                               'В 67-м году стали лауреатами “Весны в политехническом” (кстати, мало кто '
                               'знает, что традиция проведения “студенческих весен” пошла от нас). В '
                               'стройотряд летом поехали уже с репертуаром из десяти песен.\n'
                               '\n'
                               'Вместе с венграми из будапештского экономического института строили в '
                               'Баян-Ауле Павлодарской области кошары и Дом культуры. А вечером пели у '
                               'костра. Название “Дос-Мукасан” предложил командир венгерского стройотряда '
                               'Янош Картош. Мы удивились: вроде ни в казахском, ни в русском языках такого '
                               'слова нет. А он говорит: “Это составлено из первых слогов ваших имен – '
                               'Досыма, Мурата, Камита (так они назвали Хамита) и Сани. Так мы стали '
                               '“Дос-Мукасаном”. Потом меня, правда, приглашали в горком партии. Дескать, вы '
                               'такие популярные, давайте назовем вас по-человечески. Я не согласился ни в '
                               'какую.\n'
                               '\n'
                               'Галия ШИМЫРБАЕВА',
             'title_kk': '«Дос-Мұқасаннан кетіп, жыладым…» (үзінді)',
             'author_kk': 'Г. Шимырбаева',
             'description_kk': '[фото:1 маленький]\n'
                               '\n'
                               '[курсив]Орыс тілінен машиналық аударма. Мәтін ішінара тексерілді; '
                               'редакторлық түзету қажет болуы мүмкін.[/курсив]\n'
                               '\n'
                               '[абзац:отступ=2em]— Ансамбль құру идеясы болған жоқ. Бір тамаша күн (дәлірек '
                               'айтсақ, 1966 жылдың бірінші қыркүйегі) біз, автоматика факультетінің 2 курс '
                               'студенттері, демалыстан кейін жатақханаға оралдық. Кешке көрші бөлмеден төрт '
                               'досымыз – мен, Мұрат Құсайынов, Хамит Санбаев және Мейербек Молдабеков – '
                               'курстас студенттерге қонаққа шақырылды. Олар үшін гитараның сүйемелдеуімен '
                               'ән шырқадық. Мен ең білімді (аккордеон сыныбында музыка мектебі) ретінде '
                               'дауыстарға бөлуді ұсындым: бұл ерекше және әдемі болып шықты. Қыздарға '
                               'ұнады. Олар мені басқа бөлмелерге, өздерінің жатақханасына, көрші үйге кешке '
                               'шақыра бастады. «Пулеметшілердің» өз ансамблі бар деген қауесет тез '
                               'тарады.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]Хамит Санбаев – факультет комсомол ұйымының хатшысы болды '
                               '– жеміс-көкөніс базасына кіруді ұйымдастырды. Тапқан ақшаға музыкалық '
                               'аспаптар сатып алдық. Мен саксофонда ойнадым, қалғандары гитарада ойнады, ал '
                               'барабанда ойнауға тау-кен басқармасынан Саша Литвиновты шақырдық.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]1967 жылы олар «Политехникумдағы көктем» лауреаты атанды '
                               '(айтпақшы, «студенттік көктемді» өткізу дәстүрі бізден шыққанын аз адам '
                               'біледі). Жазда репертуарында он ән бар құрылыс отрядына бардық.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]Будапешт экономикалық институтының венгрлерімен бірге '
                               'Павлодар облысының Баян-ауылында сарайлар мен Мәдениет үйін салды. Ал кешке '
                               'олар отты айналып ән шырқады. «Дос-Мұқасан» атауын венгр құрылыс отрядының '
                               'командирі Янош Картос ұсынған. Біз таң қалдық: қазақ тілінде де, орыс '
                               'тілінде де мұндай сөз жоқ сияқты. Ал ол: «Бұл – Досым, Мұрат, Қамит (Хамит '
                               'деп атайтын) және Сәни деген есімдеріңіздің алғашқы буындарынан '
                               'құралған.Солай Дос-Мұқасан болдық.Бірақ, мені қалалық партия комитетіне '
                               'шақырды.Сіз соншалықты танымалсыз, сізді адамдық деп атайық '
                               'дейді.Ешқайсысына келіспедім.[/абзац]',
             'title_en': '“Leaving Dos-Mukasan, I Cried…” (excerpt)',
             'author_en': 'G. Shimyrbaeva',
             'description_en': '[фото:1 маленький]\n'
                               '\n'
                               '[курсив]Machine translation from Russian, with selected corrections. Further '
                               'editorial review may be needed.[/курсив]\n'
                               '\n'
                               '[абзац:отступ=2em]— There was no idea of \u200b\u200bcreating an ensemble. '
                               'Just one fine day (to be precise, the first of September 1966), we, '
                               'second-year students of the Faculty of Automation, returned to the dormitory '
                               'after the holidays. In the evening, four of us friends - me, Murat Kusainov, '
                               'Khamit Sanbaev and Meyerbek Moldabekov - were invited to visit fellow '
                               'students from the next room. It was for them that we sang to the '
                               'accompaniment of the guitar. I, as the most educated (music school in '
                               'accordion class), suggested dividing into voices: it turned out unusual and '
                               'beautiful. The girls liked it. They began to invite me to other rooms, to '
                               'evenings in their dorm, in the neighboring one. The rumor that the “machine '
                               'gunners” had their own ensemble spread quickly.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]Khamit Sanbaev - he was the secretary of the Komsomol '
                               'organization of the faculty - organized access to the fruit and vegetable '
                               'base. We bought musical instruments with the money we earned. I played the '
                               'saxophone, the others played guitars, and we invited Sasha Litvinov from the '
                               'mining department to play drums.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]In 1967, they became laureates of the “Spring at the '
                               'Polytechnic” (by the way, few people know that the tradition of holding '
                               '“student springs” came from us). In the summer we went to the construction '
                               'team with a repertoire of ten songs.[/абзац]\n'
                               '\n'
                               '[абзац:отступ=2em]Together with the Hungarians from the Budapest Economic '
                               'Institute, they built sheds and a House of Culture in Bayan-Aul, Pavlodar '
                               'region. And in the evening they sang around the fire. The name “Dos-Mukasan” '
                               'was proposed by the commander of the Hungarian construction team, Janos '
                               'Kartos. We were surprised: it seems that there is no such word in either the '
                               'Kazakh or Russian languages. And he says: “This is made up of the first '
                               'syllables of your names - Dosym, Murat, Kamit (that’s what they called '
                               "Khamit) and Sani. That's how we became Dos-Mukasan. Then, however, I was "
                               "invited to the city party committee. They say, you are so popular, let's "
                               "call you humanly. I didn't agree to any of it.[/абзац]"},
  'photos': [{'image': 'archive_photos/express-1995-06-30-masthead.jpg',
              'caption': 'Экспресс · 30 июня 1995 года · с. 14',
              'caption_ru': 'Экспресс · 30 июня 1995 года · с. 14',
              'caption_kk': 'Экспресс · 1995 жылғы 30 маусым · 14-бет',
              'caption_en': 'Express · 30 June 1995 · p. 14',
              'order': 0}]}]


def restore_prehistory_excerpts(apps, schema_editor):
    alias = schema_editor.connection.alias
    documents = apps.get_model('core', 'ArchiveDocument').objects.using(alias)
    photos = apps.get_model('core', 'ArchivePhoto').objects.using(alias)
    references = apps.get_model('core', 'HistoryReference').objects.using(alias)
    chapter = references.filter(chapter='history_prehistory', section='')
    # Empty installations receive these sources through import_history_sources.
    if not chapter.exists():
        return
    for entry, previous_id, order in zip(DOCUMENTS, (1414, 907), (0, 2)):
        fields = dict(entry['fields'])
        for name in ('title', 'author', 'source', 'description'):
            fields[name] = fields[name + '_ru']
        document, created = documents.get_or_create(
            legacy_source_id=entry['source_id'], defaults=fields,
        )
        if created:
            for photo in entry.get('photos', []):
                photos.create(document_id=document.pk, **photo)
        references.update_or_create(
            chapter='history_prehistory', section='', document_id=document.pk,
            defaults={'order': order, 'source_url': f"http://dos-mukasan.kz/?p={entry['source_id']}"},
        )
        chapter.filter(document__legacy_source_id=previous_id).delete()
    chapter.filter(document__legacy_source_id=1461).update(order=1)


class Migration(migrations.Migration):
    dependencies = [('core', '0019_remove_old_site_mentions')]

    operations = [migrations.RunPython(restore_prehistory_excerpts, migrations.RunPython.noop)]

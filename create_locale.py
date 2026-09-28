"""
Compiles locale .po and .mo files for KK and EN using polib.
Adds missing starter messages without replacing existing translations.
Russian is the default language (LANGUAGE_CODE='ru') — Django falls back
to the msgid when no translation is found, so ru/.po stays empty.

Run after editing translations: python create_locale.py
"""
import polib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# msgid = Russian string (shown as-is for 'ru' locale)
TRANSLATIONS = {
    'kk': {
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

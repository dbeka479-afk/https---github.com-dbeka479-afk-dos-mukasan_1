# История: выпадающее меню + 4 новые главы — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a hover dropdown to the "История" nav item listing 4 chapter links (Кумиры молодежи 60-70-х, Предыстория ансамбля, Признание, В зените славы), and build the 4 chapter pages behind those links with content ported from the old site (dos-mukasan.kz).

**Architecture:** Django server-rendered templates, no new JS — the dropdown is pure CSS (`:hover`/`:focus-within`). Each new chapter page reuses the existing `history_birth.html` visual pattern (`.hist-hero` / `.hist-article`), whose CSS is being promoted from a page-local inline `<style>` block into the shared `main.css` so 5 pages don't duplicate it.

**Tech Stack:** Django (templates + views + urls), plain CSS in `core/static/core/css/main.css`, no build step (static file served directly, cache-busted via `?v=N` query string on the `<link>`/`<script>` tags in `base.html`).

## Global Constraints

- Only the Politech-era period (1965–1975) is in scope — do not add content, links, or nav entries for anything after that period.
- No JS for the dropdown — CSS-only (`:hover` + `:focus-within`), matching the rest of the site's minimal-JS approach.
- Dropdown order (both desktop and mobile) is fixed: Кумиры молодежи 60-70-х → Предыстория ансамбля → Признание → В зените славы. "Рождение и становление" is deliberately excluded (already linked from the home page).
- Content for the 4 new pages must match the text already approved in `docs/superpowers/specs/2026-08-03-history-dropdown-menu-design.md` sections 2.1–2.4 — copy it verbatim into `{% blocktrans %}` blocks, do not paraphrase further.
- Every new/changed CSS rule goes in `core/static/core/css/main.css` — no new inline `<style>` blocks in the 4 new templates.
- Bump the cache-busting `?v=N` on `core/css/main.css` in `base.html` every task that edits `main.css`, so a stale browser cache never masks a broken change during manual verification.

---

## File Structure

- Modify `core/static/core/css/main.css` — add shared `.hist-*` component styles (Task 1) and dropdown-menu styles (Task 6).
- Modify `core/templates/core/history_birth.html` — remove the now-duplicate inline `<style>` block (Task 1).
- Modify `core/urls.py` — 4 new routes (Tasks 2–5).
- Modify `core/views.py` — 4 new view functions (Tasks 2–5).
- Create `core/templates/core/history_idols.html` (Task 2).
- Create `core/templates/core/history_prehistory.html` (Task 3).
- Create `core/templates/core/history_recognition.html` (Task 4).
- Create `core/templates/core/history_glory.html` (Task 5).
- Modify `core/templates/core/base.html` — desktop dropdown markup + mobile sub-list markup (Task 6).

This project has no meaningful automated test suite (`core/tests.py` is empty, no pytest/CI configured) — verification below uses `python manage.py check` (catches template/URL errors) and `curl` against `python manage.py runserver` (confirms real HTTP responses and page content), which is this codebase's existing manual-QA convention.

---

### Task 1: Promote `.hist-*` CSS into `main.css`, strip it from `history_birth.html`

**Files:**
- Modify: `core/static/core/css/main.css` (append at end of file, after line 1383)
- Modify: `core/templates/core/history_birth.html:1-72` (remove the `{% block extra_head %}` style block)
- Modify: `core/templates/core/base.html:67` (bump CSS cache-bust version)

**Interfaces:**
- Produces: CSS classes `.hist-hero`, `.hist-hero::before`, `.hist-hero::after`, `.hist-hero .container`, `.hist-hero__title`, `.hist-hero__chapters`, `.hist-hero__chapter`, `.hist-breadcrumb`, `.hist-breadcrumb a`, `.hist-breadcrumb a:hover`, `.hist-breadcrumb__sep`, `.hist-article`, `.hist-article h2`, `.hist-article h2:first-child`, `.hist-p`, `.hist-article blockquote`, `.hist-notes`, `.hist-notes__title`, `.hist-notes ol`, `.hist-notes li`, `.hist-cta` — available globally from `main.css` to every page that extends `base.html`. Tasks 2–5 rely on these classes existing.

- [ ] **Step 1: Append the shared CSS block to `main.css`**

Open `core/static/core/css/main.css`, go to the end of the file (currently line 1383, right after the `.about-bg-text` rule), and append:

```css

/* ══════════════════════════════════════
   ГЛАВЫ ИСТОРИИ — общий компонент
   (используется history_birth.html и всеми
   страницами глав "История" в шапке меню)
═══════════════════════════════════════ */
.hist-hero {
  position: relative; padding: 9rem 0 4rem;
  text-align: center; overflow: hidden;
}
.hist-hero::before {
  content: ''; position: absolute; inset: 0;
  background: radial-gradient(ellipse at 50% 0%, rgba(226,215,151,0.12) 0%, transparent 65%), var(--bg);
}
.hist-hero::after {
  content: ''; position: absolute; bottom: 0; left: 10%; right: 10%; height: 1px;
  background: linear-gradient(90deg, transparent, var(--gold), transparent); opacity: 0.3;
}
.hist-hero .container { position: relative; z-index: 1; }
.hist-hero__title {
  font-family: 'Cormorant Garamond', serif;
  font-size: clamp(2.6rem, 5.5vw, 4.4rem);
  color: var(--text); margin: 0.6rem 0 1.1rem; line-height: 1.12;
}
.hist-hero__chapters {
  display: flex; justify-content: center; gap: 0.7rem; flex-wrap: wrap;
  margin-top: 0.4rem;
}
.hist-hero__chapter {
  font-size: 0.68rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase;
  color: var(--gold); border: 1px solid var(--gold-dark);
  padding: 0.35rem 0.9rem; border-radius: 100px;
  background: rgba(226,215,151,0.06);
}
.hist-breadcrumb {
  display: flex; align-items: center; justify-content: center; gap: 0.6rem;
  font-size: 0.8rem; color: var(--text-muted); margin-bottom: 0.8rem; flex-wrap: wrap;
}
.hist-breadcrumb a { color: var(--text-muted); text-decoration: none; transition: color 0.2s; }
.hist-breadcrumb a:hover { color: var(--gold); }
.hist-breadcrumb__sep { color: var(--text-dim); }

.hist-article { max-width: 760px; margin: 0 auto; }
.hist-article h2 {
  font-family: 'Cormorant Garamond', serif;
  font-size: clamp(1.6rem, 3vw, 2.1rem);
  color: var(--gold);
  margin: 3rem 0 1.2rem;
}
.hist-article h2:first-child { margin-top: 0; }
.hist-p { font-size: 1rem; color: var(--text-muted); line-height: 1.9; margin-bottom: 1.2rem; text-align: justify; hyphens: auto; }
.hist-article blockquote { margin: 2rem 0; }

.hist-notes {
  max-width: 760px; margin: 3.5rem auto 0;
  padding-top: 2rem; border-top: 1px solid var(--border-light);
}
.hist-notes__title {
  font-size: 0.65rem; font-weight: 700; letter-spacing: 0.2em; text-transform: uppercase;
  color: var(--gold); margin-bottom: 1rem;
}
.hist-notes ol { padding-left: 1.3rem; }
.hist-notes li { font-size: 0.8rem; color: var(--text-dim); line-height: 1.7; margin-bottom: 0.3rem; }

.hist-cta {
  max-width: 760px; margin: 3rem auto 0;
  display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
}
```

- [ ] **Step 2: Strip the now-duplicate inline `<style>` block from `history_birth.html`**

In `core/templates/core/history_birth.html`, replace lines 1–72 (everything from the top of the file through the closing `{% endblock %}` of `extra_head`) with just the non-style header lines. The file currently starts like this:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}Рождение и становление ансамбля «Дос-Мукасан»: как в 1967 году родилось название, как менялся состав, и как студенческая группа нашла свой путь — казахский фольклор на языке рока.{% endblock %}
{% block og_description %}Рождение и становление ансамбля «Дос-Мукасан»: как в 1967 году родилось название, как менялся состав, и как студенческая группа нашла свой путь.{% endblock %}

{% block extra_head %}
<style>
.hist-hero {
...
.hist-cta {
  max-width: 760px; margin: 3rem auto 0;
  display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap;
}
</style>
{% endblock %}

{% block content %}
```

Replace all of that (lines 1–74, i.e. everything up to and including the blank line before `{% block content %}`) with:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}Рождение и становление ансамбля «Дос-Мукасан»: как в 1967 году родилось название, как менялся состав, и как студенческая группа нашла свой путь — казахский фольклор на языке рока.{% endblock %}
{% block og_description %}Рождение и становление ансамбля «Дос-Мукасан»: как в 1967 году родилось название, как менялся состав, и как студенческая группа нашла свой путь.{% endblock %}

{% block content %}
```

Everything from the original `{% block content %}` line onward (the `<section class="hist-hero">` ... through the final `{% endblock %}`) stays exactly as it is — do not touch it.

- [ ] **Step 3: Bump the CSS cache-bust version in `base.html`**

In `core/templates/core/base.html:67`, change:

```django
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=13">
```

to:

```django
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=14">
```

- [ ] **Step 4: Verify**

Run:

```bash
python manage.py check
python manage.py runserver &
sleep 2
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/rozhdenie/
curl -s http://127.0.0.1:8000/about/rozhdenie/ | grep -c "hist-hero__title"
```

Expected: `manage.py check` reports no errors; the curl status is `200`; the grep count is `1` (the `<h1 class="hist-hero__title">` is still present and the page still renders — it's now pulling its styling from `main.css` instead of an inline block). Open `http://127.0.0.1:8000/about/rozhdenie/` in a browser and confirm the page looks visually identical to before (gold hero title, breadcrumb, justified article text, CTA buttons at the bottom).

Stop the dev server (`kill %1` or Ctrl+C) after checking.

- [ ] **Step 5: Commit**

```bash
git add core/static/core/css/main.css core/templates/core/history_birth.html core/templates/core/base.html
git commit -m "Move shared history-chapter CSS from history_birth.html into main.css"
```

---

### Task 2: Add the "Кумиры молодежи 60-70-х" page

**Files:**
- Modify: `core/views.py:25` (insert new view function right after `history_birth`, before `about`)
- Modify: `core/urls.py:9` (insert new route right after `about/rozhdenie/`)
- Create: `core/templates/core/history_idols.html`

**Interfaces:**
- Consumes: `.hist-hero`, `.hist-breadcrumb`, `.hist-article`, `.hist-p`, `.hist-cta` CSS classes from Task 1.
- Produces: URL name `core:history_idols` (path `/about/kumiry-molodezhi/`), view function `history_idols(request)` — Task 6 links to this URL name from the nav dropdown.

- [ ] **Step 1: Add the view function**

In `core/views.py`, insert this immediately after the `history_birth` function (after line 25, before `def about(request):`):

```python
def history_idols(request):
    context = {
        'page_title': 'Кумиры молодежи 60-70-х | Дос-Мукасан',
    }
    return render(request, 'core/history_idols.html', context)
```

- [ ] **Step 2: Add the URL route**

In `core/urls.py`, insert this line immediately after the `about/rozhdenie/` line (after line 9):

```python
    path('about/kumiry-molodezhi/',     views.history_idols,         name='history_idols'),
```

- [ ] **Step 3: Create the template**

Create `core/templates/core/history_idols.html`:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}Кумиры молодежи 60-70-х — вводная глава истории ансамбля «Дос-Мукасан»: путь самодеятельного студенческого коллектива к статусу национального достояния Казахстана.{% endblock %}
{% block og_description %}Кумиры молодежи 60-70-х — вводная глава истории ансамбля «Дос-Мукасан», ставшего визитной карточкой казахстанской эстрады.{% endblock %}

{% block content %}

<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Кумиры молодежи 60-70-х" %}</span>
    </div>
    <span class="tag">{% trans "1967–1974" %}</span>
    <h1 class="hist-hero__title">{% trans "Кумиры молодежи 60-70-х" %}</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="hist-article">

      <p class="hist-p">{% blocktrans %}Студенческий вокально-инструментальный ансамбль (ВИА) «Дос-Мукасан» словно свежий ветер ворвался на музыкальную сцену 60-х годов прошлого столетия и до сих пор находится в верхних строчках рейтинга популярности. Он стал визитной карточкой казахстанской эстрады, культовым символом первых национальных хитов. И во времена наивысшего расцвета социалистической системы, и в период обретения страной суверенитета этот ансамбль считался национальным достоянием республики. Таковым он остается и сейчас.{% endblocktrans %}</p>

      <blockquote><p>{% trans "Он стал визитной карточкой казахстанской эстрады, культовым символом первых национальных хитов." %}</p></blockquote>

      <p class="hist-p">{% blocktrans %}Удивительно, как самодеятельный коллектив студентов – политехников, практически не имеющих музыкального образования, за короткий срок (1967-1974)  смог громко заявить о себе. ВИА «Дос-Мукасан» победил во всех республиканских конкурсах, Всесоюзных фестивалях и даже во Всесоюзном конкурсе профессиональных исполнителей советской песни. Он получил золотую медаль и звание лауреата Х Всемирного фестиваля молодежи и студентов в Берлине, стал лауреатом премии Ленинского комсомола Казахстана. В те времена, когда въезд и выезд из СССР был строго регламентирован, ансамбль гастролировал в Венгрии, Польше, Франции, Германии.{% endblocktrans %}</p>

      <p class="hist-p">{% blocktrans %}Спустя годы, отмечая заслуги ансамбля, его назвали «Легендой Казахстанской эстрады», зажгли «Звезду Дос-Мукасана» на аллее звезд в Караганде, при жизни увековечили в бронзовой скульптурной композиции в Павлодаре.{% endblocktrans %}</p>

    </article>

    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>

  </div>
</section>

{% endblock %}
```

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 2
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/kumiry-molodezhi/
curl -s http://127.0.0.1:8000/about/kumiry-molodezhi/ | grep -c "Кумиры молодежи 60-70-х"
```

Expected: `manage.py check` clean; HTTP status `200`; grep count `2` or more (title appears in the breadcrumb, the `<h1>`, and the `<title>` tag). Stop the dev server after checking.

- [ ] **Step 5: Commit**

```bash
git add core/views.py core/urls.py core/templates/core/history_idols.html
git commit -m "Add Кумиры молодежи 60-70-х history chapter page"
```

---

### Task 3: Add the "Предыстория ансамбля" page

**Files:**
- Modify: `core/views.py` (insert new view function right after `history_idols`)
- Modify: `core/urls.py` (insert new route right after `about/kumiry-molodezhi/`)
- Create: `core/templates/core/history_prehistory.html`

**Interfaces:**
- Consumes: same `.hist-*` classes as Task 2.
- Produces: URL name `core:history_prehistory` (path `/about/predystoriya/`), view function `history_prehistory(request)` — Task 6 links to this URL name.

- [ ] **Step 1: Add the view function**

In `core/views.py`, insert immediately after `history_idols`:

```python
def history_prehistory(request):
    context = {
        'page_title': 'Предыстория ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_prehistory.html', context)
```

- [ ] **Step 2: Add the URL route**

In `core/urls.py`, insert immediately after the `about/kumiry-molodezhi/` line:

```python
    path('about/predystoriya/',         views.history_prehistory,    name='history_prehistory'),
```

- [ ] **Step 3: Create the template**

Create `core/templates/core/history_prehistory.html`:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}Предыстория ансамбля «Дос-Мукасан»: как студенты Казахского политехнического познакомились в общежитии на Сатпаева, увлеклись музыкой «Битлз» и создали ансамбль «автоматчиков».{% endblock %}
{% block og_description %}Предыстория ансамбля «Дос-Мукасан»: студенты Казахского политехнического, общежитие на Сатпаева и первый самодеятельный ансамбль «автоматчиков».{% endblock %}

{% block content %}

<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Предыстория ансамбля" %}</span>
    </div>
    <span class="tag">{% trans "1965–1967" %}</span>
    <h1 class="hist-hero__title">{% trans "Предыстория ансамбля" %}</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="hist-article">

      <h2>{% trans "Время больших перемен" %}</h2>
      <p class="hist-p">{% blocktrans %}Ансамбль «Дос-Мукасан» сформировался в середине 60-х годов ушедшего столетия. Тогда существовали СССР, КПСС, развитой социализм противостоял загнивающему капитализму, «железный занавес» отделял Союз от капиталистических стран Запада и ограничивал права на свободу передвижения и получения информации. В начале 60-х годов советское общество вступило в новый этап — этап развёрнутого коммунистического строительства.{% endblocktrans %}</p>
      <blockquote><p>{% trans "Ансамбль «Дос-Мукасан» сформировался в середине 60-х годов ушедшего столетия." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}Советские люди жили дружно, свято верили в правое дело КПСС и в то, что «завтра будет лучше, чем вчера». Многие из тех, кто жил в те годы, считают 60-е лучшим периодом в истории СССР. Это время хрущёвской оттепели, завоевания целины и космоса. 60-е были проникнуты духом романтики, творчества и всеобщей влюблённости — время увлечения музыкой, живописью, поэзией, авторской песней. Кумирами молодёжи были Евгений Евтушенко, Андрей Вознесенский, Белла Ахмадулина, Роберт Рождественский, Булат Окуджава, Владимир Высоцкий. После полёта в космос Юрия Гагарина эта плеяда пополнилась именем начинающего казахского поэта Олжаса Сулейменова.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}На музыкальном небосклоне появились коллективы, аналогичные западным рок-группам. Но поскольку в нашей стране рок-музыка была объявлена «продуктом разлагающейся западной культуры», для них было придумано название «вокально-инструментальный ансамбль», или, сокращённо, «ВИА».{% endblocktrans %}</p>

      <h2>{% trans "Общежитие на Сатпаева" %}</h2>
      <p class="hist-p">{% blocktrans %}ВИА «Дос-Мукасан» организовали студенты Казахского политехнического института (КазПТИ) им. В.И. Ленина — сейчас это Казахский национальный исследовательский технический университет (КазНИТУ) им. К.И. Сатпаева. Летом 1965 года на недавно образованный факультет автоматики и вычислительной техники (АиВТ) был большой конкурс — более 10 человек на место. Досым (Дос) Сулеев, Мурат Кусаинов, Мейрбек (Мейр) Молдабеков и Шарип Омаров, приехавшие из разных уголков Казахстана, доказали своё право учиться на этом престижном факультете.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Мейр вспоминает: «Познакомились мы в конце августа 1965 года, когда только были зачислены в знаменитый политех на факультет АиВТ. Как иногородние студенты, мы стали заселяться в общежитие №1 по улице Сатпаева, 22а. Не могу до сих пор ясно объяснить, почему меня интуитивно потянуло к двум симпатичным юношам, которые держались вместе и явно хорошо знали друг друга. Я подошёл к ним, завязался дружеский разговор, и они предложили мне поселиться с ними в одной комнате. Я с удовольствием принял их приглашение. Это были Дос и Мурат».{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}В этом же общежитии жил и Камит Санбаев — он уже отслужил в армии, учился на третьем курсе и был секретарём комсомольского бюро факультета АиВТ. Шарип поселился по соседству с ним. Через год на Сатпаева, 22а появился Сагадильда (Сага) Хасенов, через два — Аскар Жанкушуков, а через три — Юра Лим. Так ребята из разных регионов оказались вместе, в одном общежитии.{% endblocktrans %}</p>

      <h2>{% trans "Битлз сквозь «железный занавес»" %}</h2>
      <p class="hist-p">{% blocktrans %}Судьба распорядилась так, что в их студенческую молодость сквозь «железный занавес» ворвалась музыка ансамбля «Битлз». Четвёрка из Ливерпуля, не пересекая границ нашей страны, совершила в ней музыкальную революцию, познакомила всех с новыми ритмами и новыми музыкальными инструментами.{% endblocktrans %}</p>
      <blockquote><p>{% trans "Четвёрка из Ливерпуля, не пересекая границ нашей страны, совершила в ней музыкальную революцию, познакомила всех с новыми ритмами и новыми музыкальными инструментами." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}Молодёжь, получив «пиратские» записи песен «битлов», распевала на свой лад «Мишель» и «Облади-Облада». Четвёрка из политеха (Дос, Мурат, Хамит и Мейр), подражая новомодному ансамблю, тоже стала осваивать игру на гитаре — совсем недавно та считалась атрибутом дворовой шпаны и признаком дурного тона. Попробовали спеть вместе самые популярные тогда песни — получилось. Среди этой четвёрки только Дос окончил музыкальную школу и играл на саксофоне и кларнете в институтском оркестре. Он и стал обучать ребят азам нотной грамоты, показал несложные аккорды и разложил песни на несколько голосов. Получилось необычно и красиво.{% endblocktrans %}</p>

      <h2>{% trans "Первые успехи «автоматчиков»" %}</h2>
      <p class="hist-p">{% blocktrans %}Первое выступление второкурсников, вернувшихся с сельхозработ, состоялось на дне рождения девушки из соседней комнаты в общежитии. Весь вечер ребята пели под аккомпанемент семиструнных гитар. Слух о том, что у «автоматчиков» появился свой ансамбль, распространился быстро. Их стали приглашать во все общежития института и студенческие клубы, по воскресеньям — организовывать танцы в вестибюле. Специфическое звучание саксофона, который Дос иногда брал из институтского оркестра, придавало их исполнению новомодную джазовую окраску.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Весной 1967 года ансамбль «автоматчиков» участвовал в конкурсе художественной самодеятельности института. Когда жюри присудило ему первое место, ребята больше удивились, чем обрадовались.{% endblocktrans %}</p>
      <blockquote><p>{% trans "Когда жюри присудило «автоматчикам» первое место, ребята больше удивились, чем обрадовались. Это был их первый успех." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}Если раньше ребята играли в основном «для себя», то теперь задумались о создании серьёзного ансамбля. Особенно «горел» этим желанием Камит — он видел хорошие ансамбли в Германии, где служил до поступления в институт, и мечтал создать нечто подобное. Не было ничего — ни хороших инструментов, ни нот. Был только безоглядный энтузиазм юности.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Камит, как секретарь комсомольского бюро факультета АиВТ, организовал работу студентов трёх младших курсов на плодоовощной базе. Заработанные за неделю деньги потратили на покупку музыкальных инструментов и усилительной аппаратуры. К гитарам (соло и ритм) прибавились саксофон для Доса и ударник — играть на нём пригласили из институтского оркестра Сашу Литвинова, студента горного факультета.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Летом после второго курса Дос, Мурат и Саша в составе студенческого строительного отряда работали в совхозе «Баянаульский» Павлодарской области. Районным штабом руководил Камит. Трудовой день в стройотряде заканчивался танцами и песнями — играл в основном квартет «автоматчиков» в составе Доса, Мурата, Хамита и Сани. Вернувшийся из Павлодара ансамбль уже назывался по-новому — «Дос-Мукасан», а явный лидер ребят Дос стал его художественным руководителем.{% endblocktrans %}</p>

      <h2>{% trans "Память в бронзе" %}</h2>
      <p class="hist-p">{% blocktrans %}Через 40 лет, осенью 2008 года, в Павлодаре, где ансамбль политехников получил своё название, открыли музей «Дос-Мукасана» и установили бронзовую скульптурную композицию группы. «Это дань уважения творчеству музыкантов, которые, будучи ещё студентами, организовали такой замечательный коллектив и завоевали истинную любовь народа», — отметил Ерлан Арын, ректор Павлодарского госуниверситета имени С. Торайгырова, инициатор установки монумента. У центрального входа университета эта бронзовая композиция стоит и сегодня.{% endblocktrans %}</p>

    </article>

    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>

  </div>
</section>

{% endblock %}
```

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 2
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/predystoriya/
curl -s http://127.0.0.1:8000/about/predystoriya/ | grep -c "hist-article"
```

Expected: `manage.py check` clean; HTTP `200`; grep count `1`. Stop the dev server after checking.

- [ ] **Step 5: Commit**

```bash
git add core/views.py core/urls.py core/templates/core/history_prehistory.html
git commit -m "Add Предыстория ансамбля history chapter page"
```

---

### Task 4: Add the "Признание" page

**Files:**
- Modify: `core/views.py` (insert new view function right after `history_prehistory`)
- Modify: `core/urls.py` (insert new route right after `about/predystoriya/`)
- Create: `core/templates/core/history_recognition.html`

**Interfaces:**
- Consumes: same `.hist-*` classes as Task 2.
- Produces: URL name `core:history_recognition` (path `/about/priznanie/`), view function `history_recognition(request)` — Task 6 links to this URL name.

- [ ] **Step 1: Add the view function**

In `core/views.py`, insert immediately after `history_prehistory`:

```python
def history_recognition(request):
    context = {
        'page_title': 'Признание | Дос-Мукасан',
    }
    return render(request, 'core/history_recognition.html', context)
```

- [ ] **Step 2: Add the URL route**

In `core/urls.py`, insert immediately after the `about/predystoriya/` line:

```python
    path('about/priznanie/',            views.history_recognition,   name='history_recognition'),
```

- [ ] **Step 3: Create the template**

Create `core/templates/core/history_recognition.html`:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}Признание ансамбля «Дос-Мукасан»: делегаты съезда ЛКСМ Казахстана, новые солисты, гастроли и фильм-концерт о студенческой группе.{% endblock %}
{% block og_description %}Признание ансамбля «Дос-Мукасан»: от общежития до делегатов комсомольского съезда и фильма-концерта о коллективе.{% endblock %}

{% block content %}

<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Признание" %}</span>
    </div>
    <span class="tag">{% trans "1969–1971" %}</span>
    <h1 class="hist-hero__title">{% trans "Признание" %}</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="hist-article">

      <h2>{% trans "Первая любовь публики" %}</h2>
      <p class="hist-p">{% blocktrans %}Признание к «Досам» пришло практически сразу. Вначале их полюбили девочки из общежития — сшили ребятам костюмы для выступлений, немного «колхозные» (бархат, бахрома), но всё-таки первые сценические костюмы. Затем всё студенчество Алма-Аты признало и полюбило «Досов», а позже ими стало гордиться и помогать руководство КазПТИ. За короткий срок «Дос-Мукасан» стал одним из лучших творческих коллективов республики, заслужил авторитет и почётные звания, а всенародная любовь к ним не знала границ. Музыкантов узнавали, совершенно незнакомые люди жали им руки, подражали в одежде, причёсках, их именами называли новорождённых мальчиков.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Теперь сложно в деталях проследить, как непрофессиональный коллектив сумел достичь таких успехов. Но факт остаётся фактом: в общежитиях политеха рождались песни, оставшиеся в памяти нескольких поколений, концертные программы готовились ночами, на гастроли ездили в дни каникул и отпусков. А слава становилась всё более громкой.{% endblocktrans %}</p>

      <h2>{% trans "Делегаты комсомольского съезда" %}</h2>
      <blockquote><p>{% trans "Весной 1970 г. ребята были удостоены высокой чести — стали делегатами ХII съезда ЛКСМ Казахстана." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}Весной 1970 года ребята были удостоены высокой чести — стали делегатами ХII съезда ЛКСМ Казахстана. Значит, их признали комсомольские, а следовательно, и партийные органы республики — и это несмотря на то, что играть поп-музыку считалось несерьёзным делом и даже «тлетворным влиянием Запада». Позже, в июне 1972 года, ансамбль выдвинули на соискание премии Ленинского комсомола Казахстана.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Летом 1970 года основные музыканты (Дос, Мурат, Мейр и Шарип) окончили институт, но не разъехались по стране, а остались работать на факультете автоматики и в вычислительном центре. Несмотря на серьёзное увлечение музыкой, постоянные репетиции и концерты, «Досы» очень серьёзно относились к учёбе: Мейр и Коля были ленинскими стипендиатами, Дос и Юра получали повышенную стипендию. После окончания института Камита, Мейра, Доса и Юру рекомендовали в аспирантуру московских вузов: Мейр и Камит уехали в Москву в 1972 году, Дос — в 1973-м, а в 1975-м туда же перебрался и Юра. А пока они были вместе.{% endblocktrans %}</p>

      <h2>{% trans "Новые голоса" %}</h2>
      <p class="hist-p">{% blocktrans %}Состав ансамбля пополнился новыми солистами. Весной 1971 года в группу пригласили (переманили из коллектива «Прометей») Бахытжана (Бахыта) Джумадилова — он очень органично влился в ансамбль, пел сольно и в дуэте с Катей, был блистательным ведущим концертов «Дос-Мукасана». Позже народ назовёт Бахыта «Мистером Кудаша» и «Лицом ансамбля «Дос-Мукасан»». Вскоре в ансамбле появилась и стройная красавица Тасхан (Тася) Нарбаева, ассистент режиссёра на казахском телевидении.{% endblocktrans %}</p>

      <h2>{% trans "Сцена, конкурсы, гастроли" %}</h2>
      <p class="hist-p">{% blocktrans %}Ребятам важно было не останавливаться на достигнутом. Они оттачивали своё мастерство, создавали новые произведения, ставшие впоследствии легендарными хитами казахского народа. «Досы» принимали активное участие в смотрах, конкурсах и фестивалях, которые в то время были очень популярны среди студенческой молодёжи, и давали многочисленные концерты — выступали уже на одной сцене с заслуженными артистами, лауреатами различных конкурсов, давали даже сольные концерты. Каждое выступление было триумфом. Гастрольный график «Дос-Мукасана» был достаточно плотным — ансамбль популяризировал Казахстан повсюду, где доводилось выступать: в братских республиках, в Венгрии, в Польше, во Франции.{% endblocktrans %}</p>

      <h2>{% trans "Фильм о «Дос-Мукасане»" %}</h2>
      <p class="hist-p">{% blocktrans %}Летом 1971 года известный российский режиссёр документального кино Вилен Визильтер снял фильм-концерт о «Дос-Мукасане». Главный рассказчик в нём — Бахыт, совсем ещё мальчишка. На чёрно-белых кадрах записаны репетиции песен «Алатау», «Сағындым сені», «Құдаша», новой песни Мурата «Ты моя мечта» и фрагменты свадьбы Шарипа и Курманай. По просьбе режиссёра Дос написал для фильма лирическую песню «Алматы түні» (Алматинская ночь) на стихи казахского поэта Тұманбая Молдағалиева — она стала лейтмотивом всей картины. Пресса не осталась в стороне: фотографии ансамбля появились на обложках популярного казахстанского и финского журналов.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Песни «Дос-Мукасана» волновали слушателей независимо от возраста и становились шлягерами. Их передавали по радио, часто показывали фильм-концерт «Дос-Мукасан», теперь можно было послушать их и на пластинках. Кроме официальных записей на виниле встречались и кустарные копии «на рёбрышках» — на старых рентгеновских снимках, которые продавали на базарах.{% endblocktrans %}</p>

    </article>

    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>

  </div>
</section>

{% endblock %}
```

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 2
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/priznanie/
curl -s http://127.0.0.1:8000/about/priznanie/ | grep -c "hist-article"
```

Expected: `manage.py check` clean; HTTP `200`; grep count `1`. Stop the dev server after checking.

- [ ] **Step 5: Commit**

```bash
git add core/views.py core/urls.py core/templates/core/history_recognition.html
git commit -m "Add Признание history chapter page"
```

---

### Task 5: Add the "В зените славы" page

**Files:**
- Modify: `core/views.py` (insert new view function right after `history_recognition`)
- Modify: `core/urls.py` (insert new route right after `about/priznanie/`)
- Create: `core/templates/core/history_glory.html`

**Interfaces:**
- Consumes: same `.hist-*` classes as Task 2.
- Produces: URL name `core:history_glory` (path `/about/v-zenite-slavy/`), view function `history_glory(request)` — Task 6 links to this URL name.

- [ ] **Step 1: Add the view function**

In `core/views.py`, insert immediately after `history_recognition`:

```python
def history_glory(request):
    context = {
        'page_title': 'В зените славы | Дос-Мукасан',
    }
    return render(request, 'core/history_glory.html', context)
```

- [ ] **Step 2: Add the URL route**

In `core/urls.py`, insert immediately after the `about/priznanie/` line:

```python
    path('about/v-zenite-slavy/',       views.history_glory,         name='history_glory'),
```

- [ ] **Step 3: Create the template**

Create `core/templates/core/history_glory.html`:

```django
{% extends 'core/base.html' %}
{% load i18n static %}
{% block title %}{{ page_title }}{% endblock %}
{% block meta_description %}В зените славы: как ансамбль «Дос-Мукасан» победил на Всесоюзном конкурсе в Минске 1973 года и стал лауреатом Х Всемирного фестиваля молодёжи и студентов в Берлине.{% endblock %}
{% block og_description %}В зените славы: победа «Дос-Мукасана» в Минске и золотая медаль Х Всемирного фестиваля молодёжи и студентов в Берлине, 1973 год.{% endblock %}

{% block content %}

<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "В зените славы" %}</span>
    </div>
    <span class="tag">{% trans "1973 год" %}</span>
    <h1 class="hist-hero__title">{% trans "В зените славы" %}</h1>
  </div>
</section>

<section class="section">
  <div class="container">
    <article class="hist-article">

      <h2>{% trans "1973 — звёздный год" %}</h2>
      <p class="hist-p">{% blocktrans %}К 1973 году «Дос-Мукасан» в Казахстане уже знали все. Самодеятельный студенческий ансамбль Казахского политехнического не раз бывал лауреатом различных конкурсов: в 1969 году — в Венгрии, в 1970-м — в Польше, в 1971-м — в Ташкенте, в 1972-м — во Франции. А ещё были записи на радио, частые выступления по телевидению, две пластинки стотысячным тиражом фирмы «Мелодия» и новая, уже запущенная в производство. Летом в Минске был запланирован Всесоюзный конкурс профессиональных исполнителей советской песни и вокально-инструментальных ансамблей. В Казахстане ещё не было профессиональных ВИА, а из самодеятельных коллективов самым лучшим по музыкальному уровню был «Дос-Мукасан» из политеха. В Министерстве культуры КазССР решили послать именно его. «Но ведь мы — не профессионалы», — пытался возразить Дос заместителю министра культуры Ж. Еркимбекову. «Не беспокойся, справку о соответствии профессиональному уровню мы дадим», — ответил он.{% endblocktrans %}</p>

      <h2>{% trans "Подготовка к конкурсу" %}</h2>
      <p class="hist-p">{% blocktrans %}До конкурса оставалась всего неделя, а тут ещё изменения в составе: вместо ритм-гитариста Мейра, поступившего в аспирантуру и уехавшего в Москву, в ансамбль был принят Аскар Джанкушуков, студент 5 курса АиВТ. Отец Бахыта, не приветствующий увлечение сына музыкой, запретил ему ехать в Минск — специально для конкурса в коллектив пригласили студента консерватории Нуртаса Кусаинова.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Готовились по жёсткому графику, без выходных. На конкурс взяли две песни Доса — «Той жыры» и «Алматы түні», а вместо запланированной народной «Елімай» Нуртас предложил исполнить «Соловьи России» Владимира Левашова — сложную, лиричную и патриотичную песню, аранжированную Досом с Муратом. Национальный колорит решили подчеркнуть звучанием старинных казахских инструментов — асатаяка, дангыры и шаңқобыза, о которых рассказал и показал свою коллекцию доцент института искусств Болат Сарыбаев.{% endblocktrans %}</p>

      <h2>{% trans "Минский конкурс" %}</h2>
      <p class="hist-p">{% blocktrans %}В Минск ребята приехали, слегка робея от собственной дерзости — предстояло соревноваться на равных с профессиональными коллективами: белорусскими «Песнярами», «Москвичами», «Девчатами», украинской «Кобзой», ленинградской «Калинкой». Жюри возглавляла лауреат премии Ленинского комсомола Александра Пахмутова. 10 дней, с 2 по 11 июня, шла борьба за звание лауреата и путёвку на Х Всемирный фестиваль молодёжи и студентов в Берлине.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Самым трудным был первый тур — исполнили «Алматы түні», в самом важном месте чуть не подвела аппаратура. «Дос-Мукасан» в числе девяти коллективов прошёл во второй тур, где исполнял «Соловьи России»: в начале песни на гитаре оборвалась струна, но выручил Владимир Мулявин, руководитель «Песняров» — вынес на сцену струну и помог установить её. В третьем туре ребята «на ура» исполнили свой хит «Той жыры».{% endblocktrans %}</p>
      <blockquote><p>{% trans "Среди вокально-инструментальных ансамблей первое место и звание лауреата Всесоюзного конкурса завоевали «Песняры» из Белоруссии. Вторая ступенька осталась свободной. На третьей — «Москвичи», «Дос-Мукасан» из Казахстана и «Кобза» с Украины." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}За лучшую обработку советской песни «Соловьи России» ансамбль был награждён специальным призом ЦК комсомола СССР, а исполнитель Нуртас Кусаинов назван «казахстанским соловьём». Благодаря «липовой» справке они выступили в числе профессионалов — и профессионалы признали их: ансамбль стал лауреатом и получил путёвку в Берлин на Х Всемирный фестиваль молодёжи и студентов. Пусть формально та справка была «липой», но их музыка «липой» не была никогда.{% endblocktrans %}</p>

      <h2>{% trans "Признание всей страны" %}</h2>
      <p class="hist-p">{% blocktrans %}В Минске имя алматинской группы «Дос-Мукасан» прозвучало на всю страну, выступления записывались для интервидения и передавались по радиоканалу «Маяк». Песня «Той жыры» («Свадебная») полюбилась многочисленным слушателям Советского Союза — слова перевёл на русский язык поэт-песенник Юрий Жуков, и известная группа «Москвичи» несколько лет исполняла её в своих концертных программах. В алматинском аэропорту ребят встречали, как триумфаторов — девушки в национальных костюмах, цветы, журналисты, импровизированный митинг, плавно перешедший в пресс-конференцию.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}Через два года в докладе на Пленуме правления Союза композиторов СССР Александра Пахмутова скажет о ВИА: «Именно в Минске впервые по-настоящему обрели права гражданства вокально-инструментальные ансамбли... Такие ансамбли, как белорусские «Песняры», украинская «Кобза», «Дос-Мукасан» в Казахстане, «Поющие гитары», «Самоцветы» в России и другие, несомненно, популярны и заслуженно любимы».{% endblocktrans %}</p>

      <h2>{% trans "Берлин: Х Всемирный фестиваль молодёжи" %}</h2>
      <p class="hist-p">{% blocktrans %}Как победитель Минского конкурса, «Дос-Мукасан» получил путёвку на Х Всемирный фестиваль молодёжи и студентов в Берлине (28 июля — 5 августа 1973 г.). Сначала ансамбль вообще не включили в состав казахстанской делегации — помогло специальное приглашение из Москвы, организованное А. Пахмутовой и Н. Добронравовым. Пришлось срочно разучивать новый, фестивальный репертуар: «Тебе комсомол», «Гимн демократической молодёжи», «Катюшу», «Калинку», «Подмосковные вечера», «Песню о мире» на немецком, «Белла чао» на итальянском.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}9 июля художественная группа советской делегации из 400 артистов собралась в Москве. Художественным руководителем 10-й бригады, куда входил «Дос-Мукасан», назначили Досыма Сулеева. 25 июля делегация выехала в Берлин на специальном поезде — весь путь превратился в импровизированную сцену: на каждой остановке звучали кавказские ритмы, украинские песни, узбекские барабаны. Казахстанский вагон оказался самым весёлым и красочным, и руководитель советской делегации, секретарь ЦК ВЛКСМ Евгений Тяжельников, лично поблагодарил ребят за задор.{% endblocktrans %}</p>
      <p class="hist-p">{% blocktrans %}28 июля 1973 года на стадионе Вельтфестштадиум состоялось торжественное открытие фестиваля — 25600 участников из 140 стран мира. «Досам» навсегда запомнилось выступление на сцене в центре Берлина, когда они на чистейшем немецком языке спели «Песню о мире», и тысячеголосый хор подхватил знакомую мелодию. Всего в одном Берлине их бригада дала более 25 выступлений — в Театре им. М. Горького, Доме дружбы ГДР — СССР, Берлинском университете им. Гумбольдта и на многих заводах, фабриках, в школах и институтах.{% endblocktrans %}</p>
      <blockquote><p>{% trans "Из семи ансамблей советских республик, выступавших на фестивале, только два были награждены дипломами и золотыми медалями лауреатов. Это — «Песняры» и «Дос-Мукасан»." %}</p></blockquote>
      <p class="hist-p">{% blocktrans %}Когда объявили: «Лауреатом Х Всемирного фестиваля молодёжи и студентов объявляется ВИА из Советского Союза «Дос-Мукасан»», состояние ребят было непередаваемым. Они радовались за себя, за отечество, за свой политех — и за то, что смогли достойно удержать знамя национального искусства Казахстана. А дома их возвращения уже ждали с нетерпением — новых концертов и новых песен.{% endblocktrans %}</p>

    </article>

    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>

  </div>
</section>

{% endblock %}
```

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 2
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/v-zenite-slavy/
curl -s http://127.0.0.1:8000/about/v-zenite-slavy/ | grep -c "hist-article"
```

Expected: `manage.py check` clean; HTTP `200`; grep count `1`. Stop the dev server after checking.

- [ ] **Step 5: Commit**

```bash
git add core/views.py core/urls.py core/templates/core/history_glory.html
git commit -m "Add В зените славы history chapter page"
```

---

### Task 6: Wire up the hover dropdown menu (desktop + mobile)

**Files:**
- Modify: `core/static/core/css/main.css` (append dropdown CSS after the block added in Task 1)
- Modify: `core/templates/core/base.html` (desktop nav `<li>` for "История", mobile menu, cache-bust version bump)

**Interfaces:**
- Consumes: URL names `core:history_idols`, `core:history_prehistory`, `core:history_recognition`, `core:history_glory` (produced by Tasks 2–5) and `core:about`, `core:home` (already existing).

- [ ] **Step 1: Append dropdown CSS to `main.css`**

Append this at the end of `core/static/core/css/main.css` (after the `.hist-cta` rule added in Task 1):

```css

/* ══════════════════════════════════════
   ВЫПАДАЮЩЕЕ МЕНЮ «ИСТОРИЯ»
═══════════════════════════════════════ */
.nav__item--dropdown { position: relative; }
.nav__dropdown {
  position: absolute; top: 100%; left: 50%;
  transform: translateX(-50%) translateY(-6px);
  min-width: 240px;
  padding: 1.1rem 0 0.6rem;
  background: rgba(24,10,10,0.97);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  border: 1px solid var(--border);
  border-radius: 10px;
  box-shadow: 0 18px 40px rgba(0,0,0,0.5);
  display: flex; flex-direction: column;
  opacity: 0; visibility: hidden; pointer-events: none;
  transition: opacity var(--tr), transform var(--tr), visibility var(--tr);
  z-index: 1001;
}
.nav__item--dropdown:hover .nav__dropdown,
.nav__item--dropdown:focus-within .nav__dropdown {
  opacity: 1; visibility: visible; pointer-events: auto;
  transform: translateX(-50%) translateY(0);
}
.nav__dropdown-link {
  display: block;
  padding: 0.6rem 1.4rem; font-size: 0.74rem; font-weight: 600;
  letter-spacing: 0.06em; text-transform: none; color: var(--text-muted);
  white-space: nowrap; transition: color var(--tr), background var(--tr);
}
.nav__dropdown-link:hover { color: var(--gold); background: rgba(226,215,151,0.06); }

/* Подпункты истории в мобильном меню */
.nav__mobile-menu a.nav__mobile-sub {
  font-size: 1.1rem;
  padding-left: 1.4rem;
  opacity: 0.72;
}
```

- [ ] **Step 2: Update the desktop nav in `base.html`**

In `core/templates/core/base.html`, find this block (inside `<ul class="nav__links">`):

```django
      <li><a href="{% url 'core:about' %}"
        {% if request.resolver_match.url_name == 'about' %}class="active"{% endif %}>{% trans "История" %}</a></li>
```

Replace it with:

```django
      <li class="nav__item--dropdown">
        <a href="{% url 'core:about' %}"
          {% if request.resolver_match.url_name == 'about' %}class="active"{% endif %}>{% trans "История" %}</a>
        <div class="nav__dropdown">
          <a href="{% url 'core:history_idols' %}" class="nav__dropdown-link">{% trans "Кумиры молодежи 60-70-х" %}</a>
          <a href="{% url 'core:history_prehistory' %}" class="nav__dropdown-link">{% trans "Предыстория ансамбля" %}</a>
          <a href="{% url 'core:history_recognition' %}" class="nav__dropdown-link">{% trans "Признание" %}</a>
          <a href="{% url 'core:history_glory' %}" class="nav__dropdown-link">{% trans "В зените славы" %}</a>
        </div>
      </li>
```

- [ ] **Step 3: Update the mobile menu in `base.html`**

Find this line (inside `<div class="nav__mobile-menu" id="navMobile">`):

```django
  <a href="{% url 'core:about' %}"   onclick="toggleNav()">{% trans "История" %}</a>
```

Replace it with:

```django
  <a href="{% url 'core:about' %}"   onclick="toggleNav()">{% trans "История" %}</a>
  <a href="{% url 'core:history_idols' %}" class="nav__mobile-sub" onclick="toggleNav()">{% trans "Кумиры молодежи 60-70-х" %}</a>
  <a href="{% url 'core:history_prehistory' %}" class="nav__mobile-sub" onclick="toggleNav()">{% trans "Предыстория ансамбля" %}</a>
  <a href="{% url 'core:history_recognition' %}" class="nav__mobile-sub" onclick="toggleNav()">{% trans "Признание" %}</a>
  <a href="{% url 'core:history_glory' %}" class="nav__mobile-sub" onclick="toggleNav()">{% trans "В зените славы" %}</a>
```

- [ ] **Step 4: Bump the CSS cache-bust version again**

In `core/templates/core/base.html`, change (this is the same line Task 1 touched, now going from `?v=14` to `?v=15`):

```django
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=14">
```

to:

```django
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=15">
```

- [ ] **Step 5: Verify — full end-to-end check**

```bash
python manage.py check
python manage.py runserver &
sleep 2

# Every dropdown target resolves and returns 200
for path in "/about/kumiry-molodezhi/" "/about/predystoriya/" "/about/priznanie/" "/about/v-zenite-slavy/"; do
  echo -n "$path -> "
  curl -s -o /dev/null -w "%{http_code}\n" "http://127.0.0.1:8000$path"
done

# The nav markup is present on the homepage
curl -s http://127.0.0.1:8000/ | grep -c "nav__item--dropdown"
curl -s http://127.0.0.1:8000/ | grep -c "nav__dropdown-link"

# "История" itself still resolves to the overview page
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/

# "Рождение и становление" link on the homepage still works
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/about/rozhdenie/
```

Expected: all four chapter paths return `200`; both grep counts are `1` and `4` respectively (one dropdown wrapper, four dropdown links); `/about/` and `/about/rozhdenie/` both return `200`.

Then check manually in a browser (open `http://127.0.0.1:8000/`):
- Hover the mouse over "История" in the top nav — a dark gold-bordered panel fades in below it with the 4 links in order: Кумиры молодежи 60-70-х, Предыстория ансамбля, Признание, В зените славы.
- Move the mouse down into the panel without it disappearing (no dead zone), click each link, confirm it lands on the right page and back button returns to where you were.
- Click "История" itself (not a dropdown item) — lands on `/about/`.
- Shrink the browser window to mobile width (or use dev tools device mode), open the hamburger menu — the 4 sub-links appear indented directly under "История", smaller than the main links.
- Reduced-motion / keyboard check: Tab to "История" — the dropdown should appear via `:focus-within` even without hovering.

Stop the dev server after checking.

- [ ] **Step 6: Commit**

```bash
git add core/static/core/css/main.css core/templates/core/base.html
git commit -m "Add hover dropdown menu to История nav item"
```

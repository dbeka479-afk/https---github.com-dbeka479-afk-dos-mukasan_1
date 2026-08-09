# Переименование «История» → «Кумиры молодежи 60-70-х» — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the top-nav «История» item with «Кумиры молодежи 60-70-х» (adding the missing «Рождение и становление ансамбля» chapter to its hover-dropdown), reorder the main nav, retire the standalone `/about/` overview page (merging its founders grid into `history_birth.html`, redirecting the old URL), and bump the site-wide base font size.

**Architecture:** Django server-rendered templates. No new views except one `RedirectView` replacing the old `about` view; no new JS. All font scaling comes from a single `html { font-size }` change because the CSS already uses `rem` everywhere.

**Tech Stack:** Django (templates + views + urls), plain CSS in `core/static/core/css/main.css`, no build step (cache-busted via `?v=N` query string in `base.html`).

## Global Constraints

- Spec: `docs/superpowers/specs/2026-08-09-history-menu-rename-design.md` — follow it exactly; this plan implements it 1:1.
- Dropdown order (desktop nav and `history_subnav.html` pills) is fixed: Кумиры молодежи 60-70-х → Предыстория ансамбля → Рождение и становление ансамбля → Признание → В зените славы → Юбилейные концерты. (Кумиры молодежи 60-70-х is the parent link itself in the nav dropdown, so it does **not** repeat inside `.nav__dropdown` — but it stays as the first pill in `history_subnav.html`, which is a sibling-chapter switcher, not a parent menu.)
- New main-nav order: Главная → Кумиры молодежи 60-70-х → Состав → Репертуар → Галерея → Статьи.
- Every template still referencing `{% url 'core:about' %}` / the label «История» must be updated — do not leave any stale reference (grep for both before calling a task done).
- This project has no automated test suite (`core/tests.py` is empty, no pytest/CI configured). Verification uses `python manage.py check` (catches template/URL errors) and `curl` against `python manage.py runserver`, matching this codebase's existing manual-QA convention (see `docs/superpowers/plans/2026-08-03-history-dropdown-menu.md`).
- Bump the CSS cache-bust `?v=N` in `base.html` in any task that edits `main.css`.

---

## File Structure

- Modify `core/static/core/css/main.css` — base font-size (Task 1).
- Modify `core/templates/core/base.html` — CSS cache-bust bump (Task 1); nav reorder/rename/dropdown, mobile menu (Task 2).
- Modify `core/templates/core/partials/history_subnav.html` — add «Рождение и становление ансамбля» pill (Task 2).
- Modify 8 history chapter templates + `dosym.html` — breadcrumb/CTA relabel (Task 3).
- Modify `core/templates/core/history_idols.html` — breadcrumb/CTA special-case (Task 3).
- Modify `core/templates/core/history_birth.html` — add subnav include + founders grid (Task 4).
- Modify `core/views.py` — `history_birth` gains `members` context; `about` view removed; `dashboard_callback` site_links entry updated (Task 4 + Task 5).
- Modify `core/urls.py` — `about/` becomes a `RedirectView` to `core:history_idols` (Task 5).
- Modify `core/sitemaps.py` — drop `'core:about'` (Task 5).
- Delete `core/templates/core/about.html` (Task 5).

---

### Task 1: Site-wide font-size increase

**Files:**
- Modify: `core/static/core/css/main.css:279`
- Modify: `core/templates/core/base.html:67`

**Interfaces:** None (pure CSS constant change, no new classes/functions).

- [ ] **Step 1: Bump the root font-size**

In `core/static/core/css/main.css`, line 279:

```css
html  { scroll-behavior: smooth; font-size: 16px; }
```

becomes:

```css
html  { scroll-behavior: smooth; font-size: 18px; }
```

- [ ] **Step 2: Bump the CSS cache-bust version**

In `core/templates/core/base.html:67`:

```html
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=27">
```

becomes:

```html
  <link rel="stylesheet" href="{% static 'core/css/main.css' %}?v=28">
```

- [ ] **Step 3: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 1
curl -s http://127.0.0.1:8000/ | grep -c "main.css?v=28"
kill %1
```

Expected: `manage.py check` reports no errors; grep count is `1`. Open `http://127.0.0.1:8000/` in a browser and confirm body text/menu/headings all look visibly larger than before.

- [ ] **Step 4: Commit**

```bash
git add core/static/core/css/main.css core/templates/core/base.html
git commit -m "style: increase site-wide base font size from 16px to 18px"
```

---

### Task 2: Nav restructure — rename, reorder, dropdown, subnav pills

**Files:**
- Modify: `core/templates/core/base.html:84-121` (desktop `.nav__links`), `:140-146` (mobile `#navMobile`)
- Modify: `core/templates/core/partials/history_subnav.html`

**Interfaces:**
- Consumes: URL names `core:history_idols`, `core:history_prehistory`, `core:history_birth`, `core:history_recognition`, `core:history_recognition_reviews`, `core:history_recognition_concerts`, `core:history_recognition_lineup`, `core:history_recognition_repertoire`, `core:history_glory`, `core:history_anniversaries`, `core:members`, `core:music`, `core:gallery`, `core:archive` — all already exist in `core/urls.py`, unchanged by this task.
- Produces: nothing new consumed by later tasks — Task 3/4/5 don't touch `base.html` or `history_subnav.html`.

- [ ] **Step 1: Replace the desktop `.nav__links` block**

In `core/templates/core/base.html`, replace lines 84-121:

```html
    <ul class="nav__links">
      <li><a href="{% url 'core:home' %}"
        {% if request.resolver_match.url_name == 'home' %}class="active"{% endif %}>{% trans "Главная" %}</a></li>

      <li class="nav__item--dropdown">
        <a href="{% url 'core:about' %}" class="nav__link--hint
          {% if request.resolver_match.url_name == 'about' or request.resolver_match.url_name == 'history_birth' or request.resolver_match.url_name == 'history_idols' or request.resolver_match.url_name == 'history_prehistory' or request.resolver_match.url_name == 'history_recognition' or request.resolver_match.url_name == 'history_glory' or request.resolver_match.url_name == 'history_anniversaries' %}active{% endif %}">{% trans "История" %}</a>
        <div class="nav__dropdown">
          <a href="{% url 'core:history_idols' %}" class="nav__dropdown-link">{% trans "Кумиры молодежи 60-70-х" %}</a>
          <a href="{% url 'core:history_prehistory' %}" class="nav__dropdown-link">{% trans "Предыстория ансамбля" %}</a>
          <div class="nav__dropdown-item--nested">
            <a href="{% url 'core:history_recognition' %}" class="nav__dropdown-link nav__dropdown-link--nested">
              {% trans "Признание" %}<span class="nav__dropdown-caret">›</span>
            </a>
            <div class="nav__subdropdown">
              <a href="{% url 'core:history_recognition_reviews' %}" class="nav__dropdown-link">{% trans "Смотры, конкурсы, фестивали" %}</a>
              <a href="{% url 'core:history_recognition_concerts' %}" class="nav__dropdown-link">{% trans "Концерты" %}</a>
              <a href="{% url 'core:history_recognition_lineup' %}" class="nav__dropdown-link">{% trans "Состав ансамбля" %}</a>
              <a href="{% url 'core:history_recognition_repertoire' %}" class="nav__dropdown-link">{% trans "Репертуар" %}</a>
            </div>
          </div>
          <a href="{% url 'core:history_glory' %}" class="nav__dropdown-link">{% trans "В зените славы" %}</a>
          <a href="{% url 'core:history_anniversaries' %}" class="nav__dropdown-link">{% trans "Юбилейные концерты" %}</a>
        </div>
      </li>

      <li><a href="{% url 'core:members' %}"
        {% if request.resolver_match.url_name == 'members' or request.resolver_match.url_name == 'member_detail' %}class="active"{% endif %}>{% trans "Состав" %}</a></li>

      <li><a href="{% url 'core:archive' %}"
        {% if request.resolver_match.url_name == 'archive' or request.resolver_match.url_name == 'archive_detail' %}class="active"{% endif %}>{% trans "Статьи" %}</a></li>

      <li><a href="{% url 'core:music' %}"
        {% if request.resolver_match.url_name == 'music' %}class="active"{% endif %}>{% trans "Репертуар" %}</a></li>

      <li><a href="{% url 'core:gallery' %}"
        {% if request.resolver_match.url_name == 'gallery' %}class="active"{% endif %}>{% trans "Галерея" %}</a></li>
    </ul>
```

with:

```html
    <ul class="nav__links">
      <li><a href="{% url 'core:home' %}"
        {% if request.resolver_match.url_name == 'home' %}class="active"{% endif %}>{% trans "Главная" %}</a></li>

      <li class="nav__item--dropdown">
        <a href="{% url 'core:history_idols' %}" class="nav__link--hint
          {% if request.resolver_match.url_name == 'history_birth' or request.resolver_match.url_name == 'history_idols' or request.resolver_match.url_name == 'history_prehistory' or request.resolver_match.url_name == 'history_recognition' or request.resolver_match.url_name == 'history_recognition_reviews' or request.resolver_match.url_name == 'history_recognition_concerts' or request.resolver_match.url_name == 'history_recognition_lineup' or request.resolver_match.url_name == 'history_recognition_repertoire' or request.resolver_match.url_name == 'history_glory' or request.resolver_match.url_name == 'history_anniversaries' %}active{% endif %}">{% trans "Кумиры молодежи 60-70-х" %}</a>
        <div class="nav__dropdown">
          <a href="{% url 'core:history_prehistory' %}" class="nav__dropdown-link">{% trans "Предыстория ансамбля" %}</a>
          <a href="{% url 'core:history_birth' %}" class="nav__dropdown-link">{% trans "Рождение и становление ансамбля" %}</a>
          <div class="nav__dropdown-item--nested">
            <a href="{% url 'core:history_recognition' %}" class="nav__dropdown-link nav__dropdown-link--nested">
              {% trans "Признание" %}<span class="nav__dropdown-caret">›</span>
            </a>
            <div class="nav__subdropdown">
              <a href="{% url 'core:history_recognition_reviews' %}" class="nav__dropdown-link">{% trans "Смотры, конкурсы, фестивали" %}</a>
              <a href="{% url 'core:history_recognition_concerts' %}" class="nav__dropdown-link">{% trans "Концерты" %}</a>
              <a href="{% url 'core:history_recognition_lineup' %}" class="nav__dropdown-link">{% trans "Состав ансамбля" %}</a>
              <a href="{% url 'core:history_recognition_repertoire' %}" class="nav__dropdown-link">{% trans "Репертуар" %}</a>
            </div>
          </div>
          <a href="{% url 'core:history_glory' %}" class="nav__dropdown-link">{% trans "В зените славы" %}</a>
          <a href="{% url 'core:history_anniversaries' %}" class="nav__dropdown-link">{% trans "Юбилейные концерты" %}</a>
        </div>
      </li>

      <li><a href="{% url 'core:members' %}"
        {% if request.resolver_match.url_name == 'members' or request.resolver_match.url_name == 'member_detail' %}class="active"{% endif %}>{% trans "Состав" %}</a></li>

      <li><a href="{% url 'core:music' %}"
        {% if request.resolver_match.url_name == 'music' %}class="active"{% endif %}>{% trans "Репертуар" %}</a></li>

      <li><a href="{% url 'core:gallery' %}"
        {% if request.resolver_match.url_name == 'gallery' %}class="active"{% endif %}>{% trans "Галерея" %}</a></li>

      <li><a href="{% url 'core:archive' %}"
        {% if request.resolver_match.url_name == 'archive' or request.resolver_match.url_name == 'archive_detail' %}class="active"{% endif %}>{% trans "Статьи" %}</a></li>
    </ul>
```

(Note: `history_recognition_reviews`/`_concerts`/`_lineup`/`_repertoire` are added to the `active` condition — they were missing from the old «История» active-check too, but fold that fix in here since we're rewriting the same line anyway.)

- [ ] **Step 2: Replace the mobile menu block**

In `core/templates/core/base.html`, replace lines 140-146:

```html
<div class="nav__mobile-menu" id="navMobile">
  <a href="{% url 'core:home' %}"    onclick="toggleNav()">{% trans "Главная" %}</a>
  <a href="{% url 'core:about' %}"   onclick="toggleNav()">{% trans "История" %}</a>
  <a href="{% url 'core:members' %}" onclick="toggleNav()">{% trans "Состав" %}</a>
  <a href="{% url 'core:archive' %}" onclick="toggleNav()">{% trans "Статьи" %}</a>
  <a href="{% url 'core:music' %}"   onclick="toggleNav()">{% trans "Репертуар" %}</a>
  <a href="{% url 'core:gallery' %}" onclick="toggleNav()">{% trans "Галерея" %}</a>
```

with:

```html
<div class="nav__mobile-menu" id="navMobile">
  <a href="{% url 'core:home' %}"         onclick="toggleNav()">{% trans "Главная" %}</a>
  <a href="{% url 'core:history_idols' %}" onclick="toggleNav()">{% trans "Кумиры молодежи 60-70-х" %}</a>
  <a href="{% url 'core:members' %}"      onclick="toggleNav()">{% trans "Состав" %}</a>
  <a href="{% url 'core:music' %}"        onclick="toggleNav()">{% trans "Репертуар" %}</a>
  <a href="{% url 'core:gallery' %}"      onclick="toggleNav()">{% trans "Галерея" %}</a>
  <a href="{% url 'core:archive' %}"      onclick="toggleNav()">{% trans "Статьи" %}</a>
```

(Leave the closing `</div>` and the language-switch block below it untouched.)

- [ ] **Step 3: Add the missing pill to `history_subnav.html`**

Read current `core/templates/core/partials/history_subnav.html`:

```html
{% load i18n %}
<div class="hist-hero__chapters">
  <a href="{% url 'core:history_idols' %}" class="hist-hero__chapter{% if active == 'idols' %} hist-hero__chapter--active{% endif %}">{% trans "Кумиры молодежи 60-70-х" %}</a>
  <a href="{% url 'core:history_prehistory' %}" class="hist-hero__chapter{% if active == 'prehistory' %} hist-hero__chapter--active{% endif %}">{% trans "Предыстория ансамбля" %}</a>
  <a href="{% url 'core:history_recognition' %}" class="hist-hero__chapter{% if active == 'recognition' %} hist-hero__chapter--active{% endif %}">{% trans "Признание" %}</a>
  <a href="{% url 'core:history_glory' %}" class="hist-hero__chapter{% if active == 'glory' %} hist-hero__chapter--active{% endif %}">{% trans "В зените славы" %}</a>
  <a href="{% url 'core:history_anniversaries' %}" class="hist-hero__chapter{% if active == 'anniversaries' %} hist-hero__chapter--active{% endif %}">{% trans "Юбилейные концерты" %}</a>
</div>
```

Replace it entirely with:

```html
{% load i18n %}
<div class="hist-hero__chapters">
  <a href="{% url 'core:history_idols' %}" class="hist-hero__chapter{% if active == 'idols' %} hist-hero__chapter--active{% endif %}">{% trans "Кумиры молодежи 60-70-х" %}</a>
  <a href="{% url 'core:history_prehistory' %}" class="hist-hero__chapter{% if active == 'prehistory' %} hist-hero__chapter--active{% endif %}">{% trans "Предыстория ансамбля" %}</a>
  <a href="{% url 'core:history_birth' %}" class="hist-hero__chapter{% if active == 'birth' %} hist-hero__chapter--active{% endif %}">{% trans "Рождение и становление ансамбля" %}</a>
  <a href="{% url 'core:history_recognition' %}" class="hist-hero__chapter{% if active == 'recognition' %} hist-hero__chapter--active{% endif %}">{% trans "Признание" %}</a>
  <a href="{% url 'core:history_glory' %}" class="hist-hero__chapter{% if active == 'glory' %} hist-hero__chapter--active{% endif %}">{% trans "В зените славы" %}</a>
  <a href="{% url 'core:history_anniversaries' %}" class="hist-hero__chapter{% if active == 'anniversaries' %} hist-hero__chapter--active{% endif %}">{% trans "Юбилейные концерты" %}</a>
</div>
```

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 1
curl -s http://127.0.0.1:8000/ | grep -c "Кумиры молодежи 60-70-х"
curl -s http://127.0.0.1:8000/ | grep -c ">История<"
curl -s http://127.0.0.1:8000/about/v-zenite-slavy/ | grep -c "Рождение и становление ансамбля"
kill %1
```

Expected: `manage.py check` clean; first grep count ≥ 1 (nav label present); second grep count `0` (no more «История» label anywhere on the homepage); third grep count `1` (new pill shows up on an existing chapter page via the shared partial). Open `http://127.0.0.1:8000/` in a browser, hover the new nav item, and confirm the dropdown shows 5 items in the order: Предыстория ансамбля, Рождение и становление ансамбля, Признание, В зените славы, Юбилейные концерты — and confirm the top-level nav order is Главная, Кумиры молодежи 60-70-х, Состав, Репертуар, Галерея, Статьи.

- [ ] **Step 5: Commit**

```bash
git add core/templates/core/base.html core/templates/core/partials/history_subnav.html
git commit -m "feat: rename История nav item to Кумиры молодежи 60-70-х, reorder nav, add Рождение и становление to dropdown"
```

---

### Task 3: Sitewide breadcrumb/CTA relabel

**Files:**
- Modify: `core/templates/core/history_prehistory.html:14,82`
- Modify: `core/templates/core/history_recognition.html:14,51`
- Modify: `core/templates/core/history_recognition_reviews.html:14`
- Modify: `core/templates/core/history_recognition_concerts.html:14`
- Modify: `core/templates/core/history_recognition_lineup.html:14`
- Modify: `core/templates/core/history_recognition_repertoire.html:14`
- Modify: `core/templates/core/history_glory.html:14,55`
- Modify: `core/templates/core/history_anniversaries.html:19,147`
- Modify: `core/templates/core/dosym.html:187`
- Modify: `core/templates/core/history_idols.html:14,39` (special case)

**Interfaces:** None — pure template text/link edits, no new context variables.

- [ ] **Step 1: Standard breadcrumb replacement (8 files)**

In each of these 8 files, replace:

```html
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
```

with:

```html
      <a href="{% url 'core:history_idols' %}">{% trans "Кумиры молодежи 60-70-х" %}</a>
```

Files: `history_prehistory.html`, `history_recognition.html`, `history_recognition_reviews.html`, `history_recognition_concerts.html`, `history_recognition_lineup.html`, `history_recognition_repertoire.html`, `history_glory.html`, `history_anniversaries.html`.

- [ ] **Step 2: Standard CTA-button replacement (5 of those 8 files)**

In `history_prehistory.html`, `history_recognition.html`, `history_glory.html`, `history_anniversaries.html`, replace:

```html
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
```

with:

```html
      <a href="{% url 'core:history_idols' %}" class="btn btn--outline">{% trans "← Кумиры молодежи 60-70-х" %}</a>
```

(`history_recognition_reviews.html`, `history_recognition_concerts.html`, `history_recognition_lineup.html`, `history_recognition_repertoire.html` have no such CTA button — breadcrumb-only, already done in Step 1.)

- [ ] **Step 3: `dosym.html` — href only, label text unchanged**

In `core/templates/core/dosym.html:187`, replace:

```html
    <a href="{% url 'core:about' %}" class="btn btn--outline">← Вернуться к истории ансамбля</a>
```

with:

```html
    <a href="{% url 'core:history_idols' %}" class="btn btn--outline">← Вернуться к истории ансамбля</a>
```

- [ ] **Step 4: `history_idols.html` special case — breadcrumb**

In `core/templates/core/history_idols.html`, replace lines 11-17:

```html
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Кумиры молодежи 60-70-х" %}</span>
    </div>
```

with:

```html
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Кумиры молодежи 60-70-х" %}</span>
    </div>
```

- [ ] **Step 5: `history_idols.html` special case — drop the self-referential CTA**

In `core/templates/core/history_idols.html:38-41`, replace:

```html
    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>
```

with:

```html
    <div class="hist-cta">
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>
```

- [ ] **Step 6: Verify no stale references remain outside `about.html`/`views.py`/`urls.py`/`sitemaps.py`**

```bash
grep -rn "core:about" core/templates/ | grep -v "core/templates/core/about.html"
```

Expected: no output (empty). (`about.html` itself, plus `views.py`/`urls.py`/`sitemaps.py`, are handled in Task 5.)

```bash
python manage.py check
python manage.py runserver &
sleep 1
curl -s http://127.0.0.1:8000/about/v-zenite-slavy/ | grep -o '<div class="hist-breadcrumb">.*</div>' | head -1
curl -s http://127.0.0.1:8000/about/kumiry-molodezhi/ | grep -c "Вся история"
kill %1
```

Expected: `manage.py check` clean; the breadcrumb line shows «Главная › Кумиры молодежи 60-70-х › В зените славы»; second grep count `0` (self-referential CTA removed from the hub page).

- [ ] **Step 7: Commit**

```bash
git add core/templates/core/history_prehistory.html core/templates/core/history_recognition.html \
  core/templates/core/history_recognition_reviews.html core/templates/core/history_recognition_concerts.html \
  core/templates/core/history_recognition_lineup.html core/templates/core/history_recognition_repertoire.html \
  core/templates/core/history_glory.html core/templates/core/history_anniversaries.html \
  core/templates/core/dosym.html core/templates/core/history_idols.html
git commit -m "feat: relabel История breadcrumbs/CTAs to Кумиры молодежи 60-70-х sitewide"
```

---

### Task 4: Merge founders grid into `history_birth.html`

**Files:**
- Modify: `core/views.py:21-25` (`history_birth` view)
- Modify: `core/templates/core/history_birth.html:9-22` (hero — add subnav include), `:70-74` (before `.hist-cta` — add members grid)

**Interfaces:**
- Consumes: `EnsembleMember` model (already imported in `core/views.py:10`), `.members-grid`/`.member-card`/`.member-card__photo`/`.member-card__avatar`/`.member-card__name`/`.member-card__role` CSS classes (already global in `main.css`, used identically in `about.html`'s old members section and in `members.html`).
- Produces: `history_birth` view now passes `members` in its context — no other task depends on this.

- [ ] **Step 1: Add `members` to the `history_birth` view context**

In `core/views.py`, replace:

```python
def history_birth(request):
    context = {
        'page_title': 'Рождение и становление ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_birth.html', context)
```

with:

```python
def history_birth(request):
    context = {
        'members': EnsembleMember.objects.filter(is_founding=True),
        'page_title': 'Рождение и становление ансамбля | Дос-Мукасан',
    }
    return render(request, 'core/history_birth.html', context)
```

- [ ] **Step 2: Add the `history_subnav.html` include to the hero**

In `core/templates/core/history_birth.html`, replace lines 9-22:

```html
<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:about' %}">{% trans "История" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Рождение и становление ансамбля" %}</span>
    </div>
    <span class="tag">{% trans "1967 год" %}</span>
    <h1 class="hist-hero__title">{% trans "Рождение и становление ансамбля" %}</h1>
  
  </div>
</section>
```

with:

```html
<section class="hist-hero">
  <div class="container">
    <div class="hist-breadcrumb">
      <a href="{% url 'core:home' %}">{% trans "Главная" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <a href="{% url 'core:history_idols' %}">{% trans "Кумиры молодежи 60-70-х" %}</a>
      <span class="hist-breadcrumb__sep">›</span>
      <span style="color:var(--text)">{% trans "Рождение и становление ансамбля" %}</span>
    </div>
    <span class="tag">{% trans "1967 год" %}</span>
    <h1 class="hist-hero__title">{% trans "Рождение и становление ансамбля" %}</h1>
    {% include "core/partials/history_subnav.html" with active="birth" %}
  </div>
</section>
```

(`history_birth.html` was deliberately excluded from Task 3's file list — it needed a second, unrelated edit in this same hero block [the subnav include below], so both its breadcrumb rename AND its subnav include land in this single Task 4 edit rather than being split across two tasks touching the same lines.)

- [ ] **Step 3: Add the founders member grid before the CTA**

In `core/templates/core/history_birth.html`, replace lines 70-74:

```html
  
    <div class="hist-cta">
      <a href="{% url 'core:about' %}" class="btn btn--outline">{% trans "← Вся история ансамбля" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>
```

with:

```html

    {% if members %}
    <div class="section-header" style="margin-top:3.5rem">
      <span class="tag">{% trans "Состав" %}</span>
      <h2 class="section-title">{% trans "Основатели ансамбля" %}</h2>
    </div>
    <div class="members-grid">
      {% for m in members %}
      <div class="member-card {% if m.is_featured %}member-card--featured{% endif %}">
        {% if m.is_featured %}<div class="member-card__badge">{% trans "Ключевой участник" %}</div>{% endif %}
        <div class="member-card__photo">
          {% if m.photo %}<img src="{{ m.photo.url }}" alt="{{ m.name }}" loading="lazy">
          {% else %}<div class="member-card__avatar">{{ m.name|first }}</div>{% endif %}
        </div>
        <h3 class="member-card__name">{{ m.name }}</h3>
        <p class="member-card__role">{{ m.role }}</p>
        <a href="{% url 'core:member_detail' m.pk %}" class="btn btn--gold btn--sm" style="margin-top:1rem">{% trans "Биография →" %}</a>
      </div>
      {% endfor %}
    </div>
    {% endif %}

    <div class="hist-cta">
      <a href="{% url 'core:history_idols' %}" class="btn btn--outline">{% trans "← Кумиры молодежи 60-70-х" %}</a>
      <a href="{% url 'core:archive' %}" class="btn btn--gold">{% trans "Смотреть архив" %}</a>
    </div>
```

(This is the same markup `about.html` used for its «УЧАСТНИКИ» section — `.section-header`, `.members-grid`, `.member-card` are all pre-existing global classes from `main.css`; no CSS changes needed.)

- [ ] **Step 4: Verify**

```bash
python manage.py check
python manage.py runserver &
sleep 1
curl -s http://127.0.0.1:8000/about/rozhdenie/ | grep -c "member-card__name"
curl -s http://127.0.0.1:8000/about/rozhdenie/ | grep -c "hist-hero__chapter"
kill %1
```

Expected: `manage.py check` clean; first grep count `4` (4 founding members in the DB); second grep count ≥ 1 (the subnav pills render). Open `http://127.0.0.1:8000/about/rozhdenie/` in a browser and confirm the founders' photo cards appear above the bottom CTA buttons, and the chapter-pill row appears under the hero title with «Рождение и становление ансамбля» highlighted active.

- [ ] **Step 5: Commit**

```bash
git add core/views.py core/templates/core/history_birth.html
git commit -m "feat: merge founders grid from about.html into Рождение и становление page"
```

---

### Task 5: Retire `/about/` — redirect, cleanup, sitemap

**Files:**
- Modify: `core/urls.py:8`
- Modify: `core/views.py:91-97` (delete `about`), `:445` (`dashboard_callback` site_links)
- Modify: `core/sitemaps.py:11`
- Delete: `core/templates/core/about.html`

**Interfaces:** None — this task only removes things; nothing later depends on the `about` view/URL name's Python-side implementation (templates were already repointed to `core:history_idols` in Tasks 2-4). The URL path `/about/` and the URL *name* `core:about` are kept (per spec §3.3) so old bookmarks/SEO links don't 404 — only what it points to changes.

- [ ] **Step 1: Replace the `about` view with a redirect in `urls.py`**

In `core/urls.py`, add the import at the top:

```python
from django.urls import path
from . import views
```

becomes:

```python
from django.urls import path
from django.views.generic.base import RedirectView
from . import views
```

Then replace:

```python
    path('about/',                      views.about,                 name='about'),
```

with:

```python
    path('about/',                      RedirectView.as_view(pattern_name='core:history_idols'), name='about'),
```

- [ ] **Step 2: Delete the `about` view function from `views.py`**

In `core/views.py`, delete lines 91-97:

```python
def about(request):
    context = {
        'members': EnsembleMember.objects.filter(is_founding=True),
        'timeline': TimelineEvent.objects.all(),
        'page_title': 'История | Дос-Мукасан',
    }
    return render(request, 'core/about.html', context)


```

(Leave the blank line pattern consistent with the surrounding functions — i.e. exactly two blank lines between `history_anniversaries` and `members`, same as everywhere else in the file. `EnsembleMember` and `TimelineEvent` stay imported: `EnsembleMember` is now used by `history_birth` (Task 4) and `members`; `TimelineEvent` is still used by `dashboard_callback` at line 440.)

- [ ] **Step 3: Update the admin dashboard quick-links entry**

In `core/views.py`, inside `dashboard_callback`, replace:

```python
            {'title': 'История',   'url': '/about/'},
```

with:

```python
            {'title': 'Кумиры молодежи 60-70-х', 'url': '/about/kumiry-molodezhi/'},
```

- [ ] **Step 4: Drop `core:about` from the sitemap**

In `core/sitemaps.py`, replace:

```python
    def items(self):
        return ['core:home', 'core:about', 'core:members',
                'core:gallery', 'core:music', 'core:archive']
```

with:

```python
    def items(self):
        return ['core:home', 'core:history_idols', 'core:members',
                'core:gallery', 'core:music', 'core:archive']
```

- [ ] **Step 5: Delete the `about.html` template**

```bash
git rm core/templates/core/about.html
```

(`git rm` both deletes the file from disk and stages the deletion, so it doesn't need a separate `git add`/`rm` step.)

- [ ] **Step 6: Verify**

```bash
grep -rn "core:about\|'core.about'" core/ --include=*.py --include=*.html
```

Expected: only the `path('about/', ...)` line in `core/urls.py` (the URL name itself is still declared, which is correct — see Interfaces above).

```bash
python manage.py check
python manage.py runserver &
sleep 1
curl -s -o /dev/null -w "%{http_code} %{redirect_url}\n" http://127.0.0.1:8000/about/
curl -s http://127.0.0.1:8000/sitemap.xml | grep -c "kumiry-molodezhi"
kill %1
```

Expected: `manage.py check` clean; first curl reports a `301`/`302` status with `redirect_url` ending in `/about/kumiry-molodezhi/`; second grep count `1`.

- [ ] **Step 7: Commit**

```bash
git add core/urls.py core/views.py core/sitemaps.py
git commit -m "feat: retire /about/ overview page, redirect to Кумиры молодежи 60-70-х"
```

---

## Final full-site sanity pass

After all 5 tasks:

```bash
python manage.py check
python manage.py runserver &
sleep 1
for path in / /about/ /about/kumiry-molodezhi/ /about/predystoriya/ /about/rozhdenie/ /about/priznanie/ /about/priznanie/repertuar/ /about/v-zenite-slavy/ /about/yubileynye-kontserty/ /dosym/; do
  echo -n "$path -> "
  curl -s -o /dev/null -w "%{http_code}\n" "http://127.0.0.1:8000$path"
done
kill %1
```

Expected: `/about/` returns `301`/`302`, every other path returns `200`. Then manually click through the site in a browser: hover «Кумиры молодежи 60-70-х» in the nav and confirm the dropdown, check the nav order, open a couple of history pages and confirm breadcrumbs/CTAs/font size, and check `/about/rozhdenie/` for the founders grid.

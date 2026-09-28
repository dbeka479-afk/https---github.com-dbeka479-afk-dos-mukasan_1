/* ============================================================
   ДОС-МУКАСАН — main.js
   Путь в проекте: core/static/core/js/main.js
   ============================================================

   СОДЕРЖАНИЕ:
   1.  Навигация — скролл, бургер, мобильное меню
   2.  Reveal-анимации при скролле (IntersectionObserver)
   3.  Виниловая пластинка — вращение
   4.  Галерея — Lightbox
   5.  Музыкальный плеер
   6.  Плавный скролл к якорям
   7.  Инициализация при загрузке
   ============================================================ */

'use strict';

/* ─────────────────────────────────────────────────────────────
   1. НАВИГАЦИЯ
   ───────────────────────────────────────────────────────────── */
const Nav = (function () {

  const nav       = document.getElementById('mainNav');
  const burger    = document.getElementById('navBurger');
  const mobileMenu = document.getElementById('navMobile');   // div с id="navMobile" в base.html

  let menuOpen = false;

  /* При скролле — добавляем класс .scrolled (тёмный фон) */
  function onScroll() {
    if (!nav) return;
    if (window.scrollY > 60) {
      nav.classList.add('scrolled');
    } else {
      nav.classList.remove('scrolled');
    }
  }

  /* Открыть / закрыть мобильное меню */
  function toggleMenu() {
    menuOpen = !menuOpen;

    if (burger) {
      burger.classList.toggle('open', menuOpen);
    }

    if (mobileMenu) {
      mobileMenu.classList.toggle('open', menuOpen);
    }

    /* Блокируем скролл страницы когда меню открыто */
    document.body.style.overflow = menuOpen ? 'hidden' : '';
  }

  /* Закрывать меню при клике по ссылке */
  function bindMenuLinks() {
    if (!mobileMenu) return;
    mobileMenu.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        if (menuOpen) toggleMenu();
      });
    });
  }

  /* Закрывать меню при нажатии Escape */
  function onKeydown(e) {
    if (e.key === 'Escape' && menuOpen) toggleMenu();
  }

  function init() {
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll(); // вызвать сразу при загрузке

    if (burger) burger.addEventListener('click', toggleMenu);
    bindMenuLinks();
    document.addEventListener('keydown', onKeydown);
  }

  return { init };

})();


/* ─────────────────────────────────────────────────────────────
   2. REVEAL-АНИМАЦИИ ПРИ СКРОЛЛЕ
   Элементы с классом .reveal появляются при попадании в экран
   ───────────────────────────────────────────────────────────── */
const Reveal = (function () {

  function init() {
    const elements = document.querySelectorAll('.reveal');
    if (!elements.length) return;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry, i) => {
          if (entry.isIntersecting) {
            /* Небольшая задержка для каскадного появления */
            setTimeout(() => {
              entry.target.classList.add('visible');
            }, i * 80);
            observer.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.12,
        rootMargin: '0px 0px -40px 0px',
      }
    );

    elements.forEach(el => observer.observe(el));
  }

  return { init };

})();



/* ─────────────────────────────────────────────────────────────
   4. LIGHTBOX — просмотр фотографий
   Использует data-атрибуты на .gallery-item:
     data-src   — URL изображения
     data-title — заголовок
     data-year  — год
   ───────────────────────────────────────────────────────────── */
const Lightbox = (function () {

  let items   = [];   // массив всех фото [{src, title, year}]
  let current = 0;    // текущий индекс
  let keyBound = false;

  /* Создаём разметку lightbox один раз */
  function createDOM() {
    if (document.getElementById('lightbox')) return;

    const lb = document.createElement('div');
    lb.id = 'lightbox';
    lb.className = 'lightbox';
    lb.innerHTML = `
      <div class="lightbox__inner">
        <button class="lightbox__close" id="lbClose" title="Закрыть">✕</button>
        <button class="lightbox__prev"  id="lbPrev"  title="Назад">‹</button>
        <img class="lightbox__img" id="lbImg" src="" alt="">
        <button class="lightbox__next"  id="lbNext"  title="Вперёд">›</button>
        <div class="lightbox__caption">
          <h3 id="lbTitle"></h3>
          <span id="lbYear"></span>
        </div>
      </div>
    `;
    document.body.appendChild(lb);

    /* Закрыть по кнопке и по клику на фон */
    document.getElementById('lbClose').addEventListener('click', close);
    lb.addEventListener('click', (e) => {
      if (e.target === lb) close();
    });

    document.getElementById('lbPrev').addEventListener('click', prev);
    document.getElementById('lbNext').addEventListener('click', next);
  }

  function open(index) {
    current = index;
    render();
    document.getElementById('lightbox').classList.add('open');
    document.body.style.overflow = 'hidden';
  }

  function close() {
    const lb = document.getElementById('lightbox');
    if (lb) lb.classList.remove('open');
    document.body.style.overflow = '';
  }

  function prev() {
    current = (current - 1 + items.length) % items.length;
    render();
  }

  function next() {
    current = (current + 1) % items.length;
    render();
  }

  function render() {
    const item = items[current];
    if (!item) return;

    const img   = document.getElementById('lbImg');
    const title = document.getElementById('lbTitle');
    const year  = document.getElementById('lbYear');

    /* Плавное появление нового изображения */
    if (img) {
      img.style.opacity = '0';
      img.src = item.src;
      img.alt = item.title || '';
      img.onload = () => {
        img.style.transition = 'opacity 0.3s ease';
        img.style.opacity = '1';
      };
    }

    if (title) title.textContent = item.title || '';
    if (year)  year.textContent  = item.year  || '';
  }

  /* Keyboard navigation */
  function onKeydown(e) {
    const lb = document.getElementById('lightbox');
    if (!lb || !lb.classList.contains('open')) return;

    if (e.key === 'ArrowLeft')  prev();
    if (e.key === 'ArrowRight') next();
    if (e.key === 'Escape')     close();
  }

  function init() {
    createDOM();
    if (!keyBound) {
      document.addEventListener('keydown', onKeydown);
      keyBound = true;
    }

    /* Собираем фото-элементы галереи (не YouTube — у них свой lightbox в gallery.html) */
    const galleryItems = document.querySelectorAll('.gallery-item:not(.gallery-item--video)');
    if (!galleryItems.length) return;

    items = Array.from(galleryItems).map(el => ({
      src:   el.dataset.src   || el.querySelector('img')?.src || '',
      title: el.dataset.title || '',
      year:  el.dataset.year  || '',
    }));

    galleryItems.forEach((el, i) => {
      el.addEventListener('click', () => open(i));
      el.style.cursor = 'pointer';
    });
  }

  return { init, open, close };

})();



/* ─────────────────────────────────────────────────────────────
   7. МОБИЛЬНОЕ МЕНЮ (вызывается из onclick в base.html)
   ───────────────────────────────────────────────────────────── */
window.toggleNav = function () {
  const menu   = document.getElementById('navMobile');
  const burger = document.getElementById('navBurger');

  if (!menu) return;

  const isOpen = menu.classList.toggle('open');
  if (burger) burger.classList.toggle('open', isOpen);
  document.body.style.overflow = isOpen ? 'hidden' : '';
};



/* ─────────────────────────────────────────────────────────────
   10. СЧЁТЧИКИ СТАТИСТИКИ
   Элементы .stat__n[data-target="57"]
   ───────────────────────────────────────────────────────────── */
const Counters = (function () {

  function animateAll() {
    document.querySelectorAll('.stat__n[data-target]').forEach(el => {
      const target   = parseInt(el.dataset.target, 10);
      const duration = 2000;
      const start    = Date.now();

      (function update() {
        const elapsed  = Date.now() - start;
        const progress = Math.min(elapsed / duration, 1);
        /* easeOutCubic */
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.round(target * eased);
        if (progress < 1) requestAnimationFrame(update);
      })();
    });
  }

  function init() {
    const statsBlock = document.querySelector('.stats');
    if (!statsBlock) return;

    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0].isIntersecting) {
          animateAll();
          observer.disconnect();
        }
      },
      { threshold: 0.3 }
    );
    observer.observe(statsBlock);
  }

  return { init };

})();



/* ─────────────────────────────────────────────────────────────
   12. ПЛАВНЫЙ СКРОЛЛ К ЯКОРЯМ
   ───────────────────────────────────────────────────────────── */
function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', (e) => {
      const target = document.querySelector(link.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });
}



/* ─────────────────────────────────────────────────────────────
   SPA-НАВИГАЦИЯ — переходы без перезагрузки страницы
   Аудио в base.html остаётся нетронутым при смене страниц.
   ───────────────────────────────────────────────────────────── */
const SpaNav = (function () {

  const SKIP_PREFIXES = ['/admin/', '/media/', '/static/'];
  const SKIP_EXTS    = ['.pdf', '.mp3', '.zip', '.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'];

  let busy = false;

  function shouldSkip(href) {
    if (!href) return true;
    if (href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return true;
    try {
      const url = new URL(href, location.href);
      if (url.origin !== location.origin) return true;
      const p = url.pathname;
      for (const prefix of SKIP_PREFIXES) { if (p.startsWith(prefix)) return true; }
      for (const ext   of SKIP_EXTS)    { if (p.endsWith(ext))       return true; }
      return false;
    } catch { return true; }
  }

  function updateActiveNav(pathname) {
    document.querySelectorAll('.nav__links a, #navMobile a').forEach(link => {
      const href = link.getAttribute('href');
      if (!href) return;
      const active = href === '/' ? pathname === '/' : pathname.startsWith(href);
      link.classList.toggle('active', active);
    });
  }

  function runPageScripts(doc) {
    doc.querySelectorAll('body script:not([src])').forEach(script => {
      const s = document.createElement('script');
      s.textContent = script.textContent;
      document.body.appendChild(s);
      s.remove();
    });
  }

  function reinit() {
    Reveal.init();
    Counters.init();
    initSmoothScroll();
    if (typeof window.gp_collectTracks === 'function') window.gp_collectTracks();
  }

  function navigate(href, push) {
    if (busy) return;
    busy = true;

    fetch(href, { headers: { 'X-SPA': '1' } })
      .then(r => { if (!r.ok) throw r; return r.text(); })
      .then(html => {
        const doc     = new DOMParser().parseFromString(html, 'text/html');
        const newMain = doc.querySelector('main');
        const curMain = document.querySelector('main');
        if (newMain && curMain) curMain.innerHTML = newMain.innerHTML;

        /* Заменяем inline-стили страницы ({% block extra_head %}) */
        document.querySelectorAll('head style').forEach(el => el.remove());
        doc.querySelectorAll('head style').forEach(style => {
          document.head.appendChild(style.cloneNode(true));
        });

        document.title = doc.title;
        if (push !== false) history.pushState({ href }, '', href);

        const pathname = new URL(href, location.href).pathname;
        updateActiveNav(pathname);
        window.scrollTo(0, 0);

        runPageScripts(doc);
        reinit();
        busy = false;
      })
      .catch(() => { location.href = href; busy = false; });
  }

  function init() {
    history.replaceState({ href: location.href }, '', location.href);

    document.addEventListener('click', e => {
      if (e.defaultPrevented) return;   // HTMX или другая библиотека уже обработала
      if (e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest('a[href]');
      if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
      if (shouldSkip(a.getAttribute('href'))) return;
      e.preventDefault();
      navigate(a.getAttribute('href'));
    });

    window.addEventListener('popstate', () => navigate(location.href, false));
  }

  return { init, navigate };

})();


/* ─────────────────────────────────────────────────────────────
   ИНИЦИАЛИЗАЦИЯ — запускаем всё после загрузки DOM
   ───────────────────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', function () {

  Nav.init();          // навигация
  Reveal.init();       // анимации появления
  Counters.init();     // счётчики статистики
  initSmoothScroll();  // плавный скролл
  SpaNav.init();       // SPA-навигация (музыка не прерывается)

});

/* ВЕРТИКАЛЬНЫЙ ЗИГЗАГ TIMELINE — JS
   Добавь в конец main.js
   ИЛИ вставь в {% block extra_js %} в about.html
*/

function toggleVTL(id) {
  const item = document.getElementById(id);
  if (!item) return;

  const isOpen = item.classList.contains('open');

  // Закрываем все открытые
  document.querySelectorAll('.vtl__item.open').forEach(el => {
    el.classList.remove('open');
    el.querySelector('.vtl__card')?.classList.remove('active');
  });

  // Открываем нажатый если не был открыт
  if (!isOpen) {
    item.classList.add('open');
    item.querySelector('.vtl__card')?.classList.add('active');
    // Плавная прокрутка
    setTimeout(() => {
      item.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }, 100);
  }
}

// Закрыть по клику вне timeline
document.addEventListener('click', function(e) {
  if (!e.target.closest('.vtl__item')) {
    document.querySelectorAll('.vtl__item.open').forEach(el => {
      el.classList.remove('open');
      el.querySelector('.vtl__card')?.classList.remove('active');
    });
  }
});

/* ─────────────────────────────────────────────────────────────
   ПЕРЕКЛЮЧАТЕЛЬ ЯЗЫКОВ
   ───────────────────────────────────────────────────────────── */
window.switchLang = function switchLang(lang) {
  var path = window.location.pathname;
  var base = path.replace(/^\/(kk|en)(\/|$)/, '/');
  if (base === '') base = '/';
  var newPath = (lang === 'ru') ? base : '/' + lang + base;
  window.location.href = newPath + window.location.search;
};

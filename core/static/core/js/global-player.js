(function () {
  'use strict';

  var tracks = [];
  var currentIdx = -1;
  var isPlaying = false;
  var isShuffle = false;
  var repeatMode = 0;

  var audio, bar, playBtn, prevBtn, nextBtn, closeBtn, shuffleBtn, repeatBtn;
  var coverEl, titleEl, albumEl, fillEl, timeEl, volSlider;
  var fullPanel, fullCoverImg, fullTitleEl, fullAlbumEl;
  var fullFill, fullThumb, fullCurrent, fullTotal, fullProgress;
  var fullPlayBtn, fullPrevBtn, fullNextBtn, fullCloseBtn;
  var fullShuffleBtn, fullRepeatBtn, fullVolSlider;
  var fullPlayIcon, miniPlayIcon;
  var lyricsBtn, lyricsBarBtn, lyricsCoverEl, lyricsTitleEl, lyricsAlbumEl, lyricsTextEl;
  var isLyricsOpen = false;
  var volBtn, volWrap, volPopover;

  var ICON_PLAY  = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.14v14l11-7-11-7z"/></svg>';
  var ICON_PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 4h4v16H6zm8 0h4v16h-4z"/></svg>';

  function fmt(sec) {
    if (!sec || isNaN(sec)) return '0:00';
    return Math.floor(sec / 60) + ':' + String(Math.floor(sec % 60)).padStart(2, '0');
  }

  function collectTracks() {
    var rows = document.querySelectorAll('.track-row');
    if (rows.length) {
      tracks = Array.from(rows).map(function (row, i) {
        return {
          src:    row.dataset.src,
          title:  row.dataset.title || (row.querySelector('.track-title') || {}).textContent || '—',
          album:  row.dataset.album || 'Дос-Мукасан',
          cover:  row.dataset.cover || '',
          lyrics: row.dataset.lyrics || '',
          index:  i
        };
      }).filter(function (t) { return t.src; });
    }
  }

  function updateActiveRows() {
    document.querySelectorAll('.track-row').forEach(function (row) {
      row.classList.toggle('playing', Number(row.dataset.index) === currentIdx);
    });
  }

  function setPlayIcon(playing) {
    if (miniPlayIcon) miniPlayIcon.innerHTML = playing ? ICON_PAUSE : ICON_PLAY;
    if (fullPlayIcon)  fullPlayIcon.innerHTML  = playing ? ICON_PAUSE : ICON_PLAY;
  }

  function setCover(el, coverSrc) {
    if (!el) return;
    el.innerHTML = coverSrc
      ? '<img src="' + coverSrc + '" alt="" style="width:100%;height:100%;object-fit:cover;display:block">'
      : '♪';
  }

  function updateTrackUI() {
    var track = tracks[currentIdx];
    if (!track) return;
    if (titleEl)      titleEl.textContent      = track.title;
    if (albumEl)      albumEl.textContent      = track.album;
    if (fullTitleEl)  fullTitleEl.textContent  = track.title;
    if (fullAlbumEl)  fullAlbumEl.textContent  = track.album;
    setCover(coverEl, track.cover);
    setCover(fullCoverImg, track.cover);
    if (fullPanel) {
      var bg = document.getElementById('gpFullBg');
      if (bg) bg.style.backgroundImage = track.cover ? 'url("' + track.cover + '")' : '';
    }
    if (lyricsTitleEl) lyricsTitleEl.textContent = track.title;
    if (lyricsAlbumEl) lyricsAlbumEl.textContent = track.album;
    setCover(lyricsCoverEl, track.cover);
    if (lyricsTextEl) lyricsTextEl.textContent = track.lyrics || 'Текст песни ещё не добавлен.';
    updateActiveRows();
  }

  function updateProgress() {
    if (!audio || !audio.duration) return;
    var pct = (audio.currentTime / audio.duration) * 100;
    if (fillEl) fillEl.style.width = pct + '%';
    if (fullFill) fullFill.style.width = pct + '%';
    if (fullThumb) fullThumb.style.left = pct + '%';
    if (timeEl) timeEl.textContent = fmt(audio.currentTime) + ' / ' + fmt(audio.duration);
    if (fullCurrent) fullCurrent.textContent = fmt(audio.currentTime);
    if (fullTotal)   fullTotal.textContent   = fmt(audio.duration);
  }

  function showBar() {
    if (!bar) return;
    bar.style.display = 'flex';
    document.body.classList.add('gp-open');
  }

  function hideBar() {
    if (!bar) return;
    bar.style.display = 'none';
    document.body.classList.remove('gp-open');
    if (fullPanel) fullPanel.classList.remove('open');
    setLyricsMode(false);
    closeVol();
  }

  function loadAndPlay(idx) {
    var track = tracks[idx];
    if (!track || !audio) return;
    currentIdx = idx;
    audio.src = track.src;
    showBar();
    updateTrackUI();
    audio.play().then(function () {
      isPlaying = true;
      setPlayIcon(true);
    }).catch(function () {
      isPlaying = false;
      setPlayIcon(false);
    });
  }

  function togglePlay() {
    if (!audio) return;
    if (!audio.src || currentIdx < 0) {
      if (tracks.length) loadAndPlay(0);
      return;
    }
    if (isPlaying) {
      audio.pause();
      isPlaying = false;
      setPlayIcon(false);
    } else {
      audio.play().then(function () {
        isPlaying = true;
        setPlayIcon(true);
      }).catch(function () {});
    }
  }

  function prevTrack() {
    if (!tracks.length) return;
    loadAndPlay((currentIdx - 1 + tracks.length) % tracks.length);
  }

  function nextTrack() {
    if (!tracks.length) return;
    var idx = (currentIdx + 1) % tracks.length;
    if (repeatMode === 2) idx = currentIdx;
    if (isShuffle && tracks.length > 1) {
      do { idx = Math.floor(Math.random() * tracks.length); } while (idx === currentIdx);
    }
    loadAndPlay(idx);
  }

  function closePlayer() {
    if (audio) { audio.pause(); audio.src = ''; }
    isPlaying = false;
    currentIdx = -1;
    setPlayIcon(false);
    hideBar();
    updateActiveRows();
  }

  function seekBar(e) {
    if (!audio || !audio.duration) return;
    var rect = (e.currentTarget || e.target).getBoundingClientRect();
    var pct = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
    audio.currentTime = pct * audio.duration;
    updateProgress();
  }

  function openFull() {
    if (currentIdx < 0 || !fullPanel) return;
    fullPanel.classList.add('open');
  }

  function closeFull() {
    if (fullPanel) fullPanel.classList.remove('open');
  }

  function setLyricsMode(on) {
    isLyricsOpen = on;
    if (fullPanel) fullPanel.classList.toggle('lyrics-mode', on);
    if (lyricsBtn) lyricsBtn.classList.toggle('active', on);
    if (lyricsBarBtn) lyricsBarBtn.classList.toggle('active', on);
  }

  function toggleLyrics() {
    if (currentIdx < 0) return;
    if (!fullPanel || !fullPanel.classList.contains('open')) {
      openFull();
      setLyricsMode(true);
      return;
    }
    setLyricsMode(!isLyricsOpen);
  }

  function toggleVol() {
    if (volPopover) volPopover.classList.toggle('open');
  }

  function closeVol() {
    if (volPopover) volPopover.classList.remove('open');
  }

  /* Global entry points — вызываются и из HTML onclick, и из addEventListener */
  window.playTrack = function (row) {
    collectTracks();
    var idx = row ? Number(row.dataset.index) : 0;
    loadAndPlay(idx);
  };
  window.gp_togglePlay = function () { togglePlay(); };
  window.gp_prev       = function () { prevTrack(); };
  window.gp_next       = function () { nextTrack(); };
  window.gp_close      = function () { closePlayer(); };
  window.gp_openFull   = function () { openFull(); };
  window.gp_closeFull  = function () { closeFull(); setLyricsMode(false); };
  window.gp_toggleLyrics = function () { toggleLyrics(); };
  window.gp_toggleVol    = function () { toggleVol(); };

  /* Вызывается после SPA-навигации — обновляет список треков */
  window.gp_collectTracks = function () {
    collectTracks();
    if (currentIdx >= 0) updateActiveRows();
  };
  window.gp_shuffle    = function () {
    isShuffle = !isShuffle;
    if (shuffleBtn)    shuffleBtn.classList.toggle('active', isShuffle);
    if (fullShuffleBtn) fullShuffleBtn.classList.toggle('active', isShuffle);
  };
  window.gp_repeat = function () {
    repeatMode = (repeatMode + 1) % 3;
    var on = repeatMode > 0;
    if (repeatBtn)    repeatBtn.classList.toggle('active', on);
    if (fullRepeatBtn) fullRepeatBtn.classList.toggle('active', on);
  };

  function init() {
    audio        = document.getElementById('gpAudio');
    bar          = document.getElementById('gpBar');
    playBtn      = document.getElementById('gpPlayBtn');
    prevBtn      = document.getElementById('gpPrevBtn');
    nextBtn      = document.getElementById('gpNextBtn');
    closeBtn     = document.getElementById('gpCloseBtn');
    shuffleBtn   = document.getElementById('gpShuffleBtn');
    repeatBtn    = document.getElementById('gpRepeatBtn');
    coverEl      = document.getElementById('gpCover');
    titleEl      = document.getElementById('gpTitle');
    albumEl      = document.getElementById('gpAlbum');
    fillEl       = document.getElementById('gpFill');
    timeEl       = document.getElementById('gpTime');
    volSlider    = document.getElementById('gpVol');
    miniPlayIcon = document.getElementById('gpPlayIcon');

    fullPanel      = document.getElementById('gpFull');
    fullCoverImg   = document.getElementById('gpFullCoverImg');
    fullTitleEl    = document.getElementById('gpFullTitle');
    fullAlbumEl    = document.getElementById('gpFullAlbum');
    fullFill       = document.getElementById('gpFullFill');
    fullThumb      = document.getElementById('gpFullThumb');
    fullCurrent    = document.getElementById('gpFullCurrent');
    fullTotal      = document.getElementById('gpFullTotal');
    fullProgress   = document.getElementById('gpFullProgress');
    fullPlayBtn    = document.getElementById('gpFullPlayBtn');
    fullPrevBtn    = document.getElementById('gpFullPrevBtn');
    fullNextBtn    = document.getElementById('gpFullNextBtn');
    fullCloseBtn   = document.getElementById('gpFullClose');
    fullShuffleBtn = document.getElementById('gpFullShuffleBtn');
    fullRepeatBtn  = document.getElementById('gpFullRepeatBtn');
    fullVolSlider  = document.getElementById('gpFullVol');
    fullPlayIcon   = document.getElementById('gpFullPlayIcon');

    lyricsBtn     = document.getElementById('gpLyricsBtn');
    lyricsBarBtn  = document.getElementById('gpLyricsBarBtn');
    lyricsCoverEl = document.getElementById('gpLyricsCover');
    lyricsTitleEl = document.getElementById('gpLyricsTitle');
    lyricsAlbumEl = document.getElementById('gpLyricsAlbum');
    lyricsTextEl  = document.getElementById('gpLyricsText');

    volBtn     = document.getElementById('gpVolBtn');
    volWrap    = document.getElementById('gpVolWrap');
    volPopover = document.getElementById('gpVolPopover');

    if (!audio || !bar) return;

    /* Клик вне попапа громкости — закрыть */
    document.addEventListener('click', function (e) {
      if (volWrap && !volWrap.contains(e.target)) closeVol();
    });

    /* Кнопки управляются через onclick в HTML (window.gp_* функции).
       Здесь только прогресс, громкость и события аудио. */

    /* Progress bars */
    var progBar = document.getElementById('gpProgress');
    if (progBar) progBar.addEventListener('click', seekBar);
    if (fullProgress) fullProgress.addEventListener('click', seekBar);

    /* Volume sliders */
    if (volSlider) volSlider.addEventListener('input', function () {
      if (audio) audio.volume = this.value / 100;
      if (fullVolSlider) fullVolSlider.value = this.value;
    });
    if (fullVolSlider) fullVolSlider.addEventListener('input', function () {
      if (audio) audio.volume = this.value / 100;
      if (volSlider) volSlider.value = this.value;
    });

    /* ── Audio events ── */
    audio.addEventListener('timeupdate', updateProgress);
    audio.addEventListener('ended', nextTrack);
    audio.addEventListener('loadedmetadata', function () {
      if (timeEl) timeEl.textContent = fmt(audio.currentTime) + ' / ' + fmt(audio.duration);
      if (fullTotal) fullTotal.textContent = fmt(audio.duration);
    });

    /* ── Keyboard ── */
    document.addEventListener('keydown', function (e) {
      if (['INPUT', 'TEXTAREA'].includes((e.target || {}).tagName)) return;
      if (e.code === 'Space' && currentIdx >= 0) { e.preventDefault(); togglePlay(); }
      if (e.code === 'ArrowLeft'  && audio.src) audio.currentTime = Math.max(0, audio.currentTime - 5);
      if (e.code === 'ArrowRight' && audio.src) audio.currentTime = Math.min(audio.duration || 0, audio.currentTime + 5);
    });

    collectTracks();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

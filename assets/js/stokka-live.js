(function () {
  var root = document.querySelector('[data-lv]');
  if (!root) return;
  var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
  var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var api = {};

  panels.forEach(function (sec) {
    var v = sec.querySelector('video');
    var play = sec.querySelector('[data-run]');
    var toggle = sec.querySelector('[data-toggle]');
    var spd = sec.querySelector('[data-speed]');
    var cp = sec.querySelector('[data-copy]');
    var status = sec.querySelector('[data-status]');
    var bar = sec.querySelector('.lv-bar span');
    var steps = Array.prototype.slice.call(sec.querySelectorAll('.lv-steps li'));
    var lines = Array.prototype.slice.call(sec.querySelectorAll('.ln'));
    var codeSteps = lines.filter(function (l) { return /await |scan\(/.test(l.textContent); });
    var pre = sec.querySelector('pre');

    function mark(list, p, ended) {
      var cur = Math.min(list.length - 1, Math.floor(p * list.length));
      list.forEach(function (el, i) {
        el.classList.toggle('is-on', !ended && i === cur && p > 0);
        el.classList.toggle('is-done', ended || i < cur);
      });
      return cur;
    }
    function paint() {
      var p = v.duration ? v.currentTime / v.duration : 0;
      var ended = v.ended;
      bar.style.width = (p * 100) + '%';
      var cur = mark(steps, p, ended);
      var c = mark(codeSteps, p, ended);
      if (!v.paused && codeSteps[c] && pre && pre.offsetParent) {
        pre.scrollTop = Math.max(0, codeSteps[c].offsetTop - pre.clientHeight / 2);
      }
      if (ended) { status.textContent = '✓ Test superato · ' + steps.length + '/' + steps.length; status.classList.add('is-pass'); }
      else if (!v.paused) { status.textContent = 'In esecuzione · ' + (cur + 1) + '/' + steps.length; status.classList.remove('is-pass'); }
      else if (p > 0) { status.textContent = 'In pausa · ' + (cur + 1) + '/' + steps.length; }
    }
    function start(fromZero) {
      if (fromZero || v.ended) v.currentTime = 0;
      v.muted = true;
      var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
    }
    v.addEventListener('timeupdate', paint);
    v.addEventListener('play', function () { sec.classList.add('is-playing'); toggle.textContent = 'Pausa'; paint(); });
    v.addEventListener('pause', function () { sec.classList.remove('is-playing'); toggle.textContent = v.ended ? 'Riproduci di nuovo' : 'Riprendi'; play.textContent = v.ended ? '↻' : '▶'; play.setAttribute('aria-label', v.ended ? 'Riproduci di nuovo' : 'Riprendi il video'); paint(); });
    v.addEventListener('ended', paint);
    v.addEventListener('click', function () { if (v.paused) start(); else v.pause(); });
    play.addEventListener('click', function () { start(); });
    toggle.addEventListener('click', function () { if (v.paused) start(); else v.pause(); });
    spd.addEventListener('click', function () {
      var fast = spd.getAttribute('aria-pressed') !== 'true';
      spd.setAttribute('aria-pressed', fast ? 'true' : 'false');
      v.playbackRate = fast ? 2 : 1;
    });
    cp.addEventListener('click', function () {
      var text = lines.map(function (l) { return l.textContent; }).join('\n');
      var done = function () { cp.textContent = 'Copiato'; setTimeout(function () { cp.textContent = 'Copia lo script'; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, done); else done();
    });
    api[sec.id] = { video: v, start: start, rate: function () { v.playbackRate = spd.getAttribute('aria-pressed') === 'true' ? 2 : 1; } };
  });

  function select(id, focus, autoplay) {
    tabs.forEach(function (t) {
      var on = t.getAttribute('aria-controls') === id;
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.tabIndex = on ? 0 : -1;
      if (on) {
        if (focus) t.focus();
        var box = t.parentNode;
        if (box.scrollWidth > box.clientWidth) box.scrollTo({ left: t.offsetLeft - 16, behavior: 'smooth' });
      }
    });
    panels.forEach(function (p) {
      var on = p.id === id;
      p.hidden = !on;
      if (!on) api[p.id].video.pause();
    });
    if (autoplay && !reduce) { api[id].video.preload = 'auto'; api[id].start(true); }
  }

  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () {
      var id = t.getAttribute('aria-controls');
      select(id, false, true);
      if (history.replaceState) history.replaceState(null, '', '#' + id);
    });
    t.addEventListener('keydown', function (e) {
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault();
      var n = tabs[(i + d + tabs.length) % tabs.length];
      select(n.getAttribute('aria-controls'), true, false);
    });
  });

  var first = location.hash.slice(1);
  if (!api[first]) first = panels[0].id;
  select(first, false, false);
  if (location.hash && api[location.hash.slice(1)]) root.scrollIntoView();

  // Autoplay the first video once the player is on screen.
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.disconnect();
        var cur = panels.filter(function (p) { return !p.hidden; })[0];
        if (cur && api[cur.id].video.paused && api[cur.id].video.currentTime === 0) api[cur.id].start(true);
      });
    }, { threshold: 0.45 });
    io.observe(root.querySelector('.lv-stage'));
  }
})();

(function () {
  document.querySelectorAll('[data-live]').forEach(function (sec) {
    var v = sec.querySelector('video');
    var run = sec.querySelector('[data-run]');
    var spd = sec.querySelector('[data-speed]');
    var cp = sec.querySelector('[data-copy]');
    var all = Array.prototype.slice.call(sec.querySelectorAll('.ln'));
    var steps = all.filter(function (l) { return /await |scan\(/.test(l.textContent); });
    function paint() {
      var p = v.duration ? v.currentTime / v.duration : 0;
      var cur = Math.min(steps.length - 1, Math.floor(p * steps.length));
      steps.forEach(function (l, i) {
        l.classList.toggle('is-on', !v.paused && i === cur || (v.ended && false));
        l.classList.toggle('is-done', i < cur || (v.ended));
      });
      if (!v.paused && steps[cur]) {
        var box = steps[cur].parentNode.parentNode;
        var t = steps[cur].offsetTop - box.clientHeight / 2;
        box.scrollTo({ top: Math.max(0, t), behavior: 'smooth' });
      }
    }
    function clear() { steps.forEach(function (l) { l.classList.remove('is-on', 'is-done'); }); }
    v.addEventListener('timeupdate', paint);
    v.addEventListener('pause', paint);
    v.addEventListener('ended', function () { run.textContent = '↻ Riesegui lo script'; paint(); });
    run.addEventListener('click', function () {
      clear(); v.currentTime = 0; v.muted = true;
      var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
      run.textContent = '▶ In esecuzione…';
    });
    spd.addEventListener('click', function () {
      var fast = spd.getAttribute('aria-pressed') !== 'true';
      spd.setAttribute('aria-pressed', fast ? 'true' : 'false');
      v.playbackRate = fast ? 2 : 1;
    });
    cp.addEventListener('click', function () {
      var text = all.map(function (l) { return l.textContent; }).join('\n');
      var done = function () { cp.textContent = 'Copiato'; setTimeout(function () { cp.textContent = 'Copia lo script'; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done); else done();
    });
  });
})();

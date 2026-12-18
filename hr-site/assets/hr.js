(function () {
  "use strict";
  var hdr = document.querySelector(".hdr");
  var scrim = document.querySelector(".scrim");
  var onScroll = function () { hdr.classList.toggle("is-scrolled", window.scrollY > 4); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---- mega menu (navigazione a scomparsa, non role=menu) ---- */
  var triggers = Array.prototype.slice.call(document.querySelectorAll("[data-mega]"));
  var openBtn = null, hoverTimer = null;
  var panelOf = function (b) { return document.getElementById(b.getAttribute("aria-controls")); };
  var close = function (focusBack) {
    if (!openBtn) return;
    var b = openBtn;
    b.setAttribute("aria-expanded", "false");
    panelOf(b).classList.remove("is-open");
    hdr.classList.remove("is-open");
    scrim.classList.remove("is-on");
    openBtn = null;
    if (focusBack) b.focus();
  };
  var open = function (b) {
    if (openBtn === b) return;
    if (openBtn) { openBtn.setAttribute("aria-expanded", "false"); panelOf(openBtn).classList.remove("is-open"); }
    b.setAttribute("aria-expanded", "true");
    panelOf(b).classList.add("is-open");
    hdr.classList.add("is-open");
    scrim.classList.add("is-on");
    openBtn = b;
  };
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)");
  triggers.forEach(function (b) {
    var panel = panelOf(b);
    b.addEventListener("click", function () { openBtn === b ? close(false) : open(b); });
    b.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); open(b); var f = panel.querySelector("a"); if (f) f.focus(); }
    });
    [b, panel].forEach(function (el) {
      el.addEventListener("mouseenter", function () {
        if (!fine.matches) return;
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { open(b); }, openBtn ? 0 : 120);
      });
      el.addEventListener("mouseleave", function () {
        if (!fine.matches) return;
        clearTimeout(hoverTimer);
        hoverTimer = setTimeout(function () { if (openBtn === b) close(false); }, 220);
      });
    });
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && openBtn) close(true); });
  document.addEventListener("click", function (e) { if (openBtn && !hdr.contains(e.target)) close(false); });
  hdr.addEventListener("focusout", function (e) { if (openBtn && e.relatedTarget && !hdr.contains(e.relatedTarget)) close(false); });
  scrim.addEventListener("click", function () { close(false); });

  /* ---- menu mobile: <dialog> modale (focus intrappolato, Esc chiude) ---- */
  var sheet = document.getElementById("sheet");
  var burger = document.querySelector(".hdr .burger");
  if (sheet && burger && typeof sheet.showModal === "function") {
    burger.addEventListener("click", function () { sheet.showModal(); sheet.focus({ preventScroll: true }); document.body.classList.add("no-scroll"); });
    sheet.addEventListener("close", function () { document.body.classList.remove("no-scroll"); burger.focus(); });
    sheet.querySelector("[data-close]").addEventListener("click", function () { sheet.close(); });
    sheet.addEventListener("click", function (e) { if (e.target.closest("a")) sheet.close(); });
  } else if (sheet && burger) {
    burger.addEventListener("click", function () { window.location.href = "/funzioni/"; });
  }

  /* ---- schede del tour prodotto (APG tabs, attivazione automatica) ---- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll('[role="tab"]'));
  var select = function (t, focus) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute("aria-selected", String(on));
      x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) t.focus();
  };
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t, false); });
    t.addEventListener("keydown", function (e) {
      var n = null;
      if (e.key === "ArrowRight") n = tabs[(i + 1) % tabs.length];
      else if (e.key === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
      else if (e.key === "Home") n = tabs[0];
      else if (e.key === "End") n = tabs[tabs.length - 1];
      if (n) { e.preventDefault(); select(n, true); }
    });
  });

  /* ---- lingua scelta a mano: la ricordiamo, così il reindirizzamento per paese non la sovrascrive ---- */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-lang]");
    if (a) document.cookie = "lang_pref=" + a.getAttribute("data-lang") + ";path=/;max-age=31536000;SameSite=Lax";
  });

  /* ---- calcolatore prezzi ---- */
  var range = document.getElementById("emp-range"), num = document.getElementById("emp-n");
  if (range && num) {
    var outA = document.getElementById("out-a"), outB = document.getElementById("out-b");
    var loc = document.documentElement.lang === "en" ? "en-IE" : "it-IT";
    var eur = new Intl.NumberFormat(loc, { style: "currency", currency: "EUR", maximumFractionDigits: 2, minimumFractionDigits: 0 });
    var update = function (n) {
      n = Math.max(1, Math.min(5000, Math.round(Number(n) || 1)));
      outA.textContent = eur.format(Math.max(n * 3.5, 30));
      outB.textContent = eur.format(Math.max(n * 9, 80));
      return n;
    };
    range.addEventListener("input", function () { num.value = update(range.value); });
    num.addEventListener("input", function () { if (num.value === "") return; range.value = Math.min(update(num.value), 200); });
    num.addEventListener("blur", function () { num.value = update(num.value); });
    update(num.value);
  }
})();

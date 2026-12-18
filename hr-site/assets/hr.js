(function () {
  "use strict";
  var hdr = document.querySelector(".hdr");
  var onScroll = function () { hdr.classList.toggle("is-scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var btn = document.querySelector(".menu-btn"), nav = document.getElementById("mnav");
  var use = btn.querySelector("use");
  var setOpen = function (open) {
    nav.hidden = !open;
    btn.setAttribute("aria-expanded", String(open));
    btn.setAttribute("aria-label", open ? "Chiudi il menu" : "Apri il menu");
    use.setAttribute("href", open ? "#i-x" : "#i-menu");
  };
  btn.addEventListener("click", function () { setOpen(nav.hidden); });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !nav.hidden) { setOpen(false); btn.focus(); }
  });

  var range = document.getElementById("emp-range"), num = document.getElementById("emp-n");
  var outA = document.getElementById("out-a"), outB = document.getElementById("out-b");
  var eur = new Intl.NumberFormat("it-IT", { style: "currency", currency: "EUR", maximumFractionDigits: 2, minimumFractionDigits: 0 });
  var price = function (n, per, min) { return Math.max(n * per, min); };
  var update = function (n) {
    n = Math.max(1, Math.min(5000, Math.round(Number(n) || 1)));
    outA.textContent = eur.format(price(n, 3.5, 30));
    outB.textContent = eur.format(price(n, 9, 80));
    return n;
  };
  range.addEventListener("input", function () { num.value = update(range.value); });
  num.addEventListener("input", function () {
    if (num.value === "") return;
    var n = update(num.value);
    range.value = Math.min(n, 200);
  });
  num.addEventListener("blur", function () { num.value = update(num.value); });
  update(num.value);
})();

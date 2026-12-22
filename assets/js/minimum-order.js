/* Minimum order calculator in the articles about it. The page already holds the answer for the starting values,
   so it reads well without this file. Nothing typed here is sent or kept. */
(() => {
  'use strict';
  document.querySelectorAll('[data-min-order]').forEach(form => {
    const en = document.documentElement.lang.startsWith('en');
    const unit = en ? ' euros' : ' euro';
    const never = en ? 'out of reach: the margin is too low' : 'non ci si arriva: il margine è troppo basso';
    const read = name => {
      const text = form.elements.namedItem(name).value.trim().replace(',', '.');
      return text === '' ? NaN : Number(text);
    };
    const show = (name, text) => {
      const node = document.querySelector('[data-min-order-out="' + name + '"]');
      if (node) node.textContent = text;
    };
    const cents = new Intl.NumberFormat(en ? 'en-IE' : 'it-IT', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const whole = new Intl.NumberFormat(en ? 'en-IE' : 'it-IT', { maximumFractionDigits: 0 });
    /* rounded up: at the amount shown the order must not lose */
    const minimum = (cost, share) => share > 0 ? whole.format(Math.ceil(cost / share - 1e-9)) + unit : never;
    const draw = () => {
      const margin = read('margin') / 100, courier = read('courier'), minutes = read('minutes'), hour = read('hour'), target = read('target') / 100;
      const good = [margin, courier, minutes, hour, target].every(n => Number.isFinite(n) && n >= 0) && margin < 1;
      const fixed = courier + minutes / 60 * hour;
      show('fixed', good ? cents.format(fixed) + unit : '—');
      show('even', good ? minimum(fixed, margin) : '—');
      show('goal', good ? minimum(fixed, margin - target) : '—');
    };
    form.addEventListener('submit', e => e.preventDefault());
    form.addEventListener('input', draw);
    draw();
  });
})();

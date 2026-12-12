document.querySelectorAll('[data-flow],[data-tabs]').forEach(function(r){r.classList.add('is-js');
var tabs=[].slice.call(r.querySelectorAll('[role=tab]')),pans=[].slice.call(r.querySelectorAll('[role=tabpanel]'));
function go(n,f){n=(n+tabs.length)%tabs.length;tabs.forEach(function(t,i){var on=i===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;pans[i].hidden=!on});if(f)tabs[n].focus()}
tabs.forEach(function(t,i){t.addEventListener('click',function(){go(i)});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(i+1,1);if(e.key==='ArrowLeft')go(i-1,1)})});go(0)});

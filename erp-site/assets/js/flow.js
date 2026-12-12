document.querySelectorAll('[data-flow],[data-tabs]').forEach(function(r){r.classList.add('is-js');
var tabs=[].slice.call(r.querySelectorAll('[role=tab]')),pans=[].slice.call(r.querySelectorAll('[role=tabpanel]'));
function go(n,f){n=(n+tabs.length)%tabs.length;tabs.forEach(function(t,i){var on=i===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;pans[i].hidden=!on});if(f)tabs[n].focus()}
tabs.forEach(function(t,i){t.addEventListener('click',function(){go(i)});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(i+1,1);if(e.key==='ArrowLeft')go(i-1,1)})});go(0)});
document.querySelectorAll('[data-vtoggle]').forEach(function(b){var v=b.parentNode.querySelector('video');if(!v)return;
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function sync(){var p=v.paused;b.textContent=p?'Riproduci':'Pausa';b.setAttribute('aria-pressed',p?'true':'false')}
v.addEventListener('play',sync);v.addEventListener('pause',sync);
v.muted=true;v.defaultMuted=true;v.setAttribute('muted','');v.playsInline=true;
function tryPlay(){if(reduce||!v.paused)return;var p=v.play();if(p&&p.catch)p.catch(function(){sync()})}
if(reduce){v.removeAttribute('autoplay');v.pause()}
else if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)tryPlay()})},{threshold:.25}).observe(v)}
else tryPlay();
if(v.readyState<2)v.addEventListener('loadeddata',tryPlay,{once:true});
sync();
b.addEventListener('click',function(){if(v.paused){reduce=false;v.play()}else v.pause()})});

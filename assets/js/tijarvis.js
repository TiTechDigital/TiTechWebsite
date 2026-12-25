// The TiJarvis page. The wave at the top is the one from the program (app/ui/threads.js in github.com/TiTechDigital/Jarvis),
// without the weather. Tap a sentence and he answers with his recorded voice, and the wave follows it.
// Loaded as a module, so older browsers simply show the page without the wave.
const MODES = ['idle', 'listening', 'thinking', 'speaking', 'asking'], still = matchMedia('(prefers-reduced-motion: reduce)');
const rgb = (hex) => { const n = parseInt(hex.trim().replace('#', ''), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255].map((c) => c / 255); };
const TONES = { listening: rgb('#46eea6'), thinking: rgb('#ffc142'), asking: rgb('#b79dff') };

const VS = `#version 300 es
precision highp float; layout(location=0) in vec2 a; uniform float N, T, lvl, scale, cy, dpr, wide, birth, reliefH, relief, w[5], spec[33]; uniform vec2 res, look; uniform sampler2D word;
out float side, hu, hv, deep, id, calm;
float voice(float u){ float p=clamp(abs(u),0.,.999)*32., s=0., n=0.; int c=int(p); for(int i=-3;i<=4;i++){ int k=c+i; float d=(float(k)-p)/1.7, q=exp(-d*d); s+=spec[min(abs(k),32)]*q; n+=q; } return s/n; }
vec2 at(float u, float v, float id){
  float e=exp(-u*u*3.2), s=voice(u), g=v<0.?-1.:1.; vec2 r=vec2(0);
  if(w[0]>.001){ float th=.45+1.1*sin(u*1.5+T*.21)+.7*sin(u*.7-T*.13), q=(.33+.07*sin(u*2.6-T*.17))*(1.+.13*sin(u*3.+id*.7+T*.4)); r+=w[0]*vec2(.1*sin(u*2.1+T*.31)+.05*sin(u*4.3-T*.23)+v*q*cos(th), v*q*sin(th)); }
  if(w[1]>.001) r+=w[1]*vec2(g*(.05+lvl*.2)*e+v*(.04+(.24+lvl*.14)*e)+sin(u*24.-T*9.)*lvl*.035*e*v, 0.);
  if(w[2]>.001){ float th=u*6.+T*2.4, q=.19+.03*sin(T*1.3); r+=w[2]*vec2(v*q*cos(th)+.05*sin(u*3.+T), v*q*sin(th)); }
  if(w[3]>.001) r+=w[3]*vec2(v*(.08+s*.7*(1.-.45*abs(u)))+.05*s*sin(u*13.+T*11.+v*2.2), v*.14*sin(u*3.+T*.8));
  if(w[4]>.001) r+=w[4]*vec2((g*(.15+.02*sin(T*2.))+v*.09)*smoothstep(1.,.45,abs(u)), 0.);
  if(relief>.001){ float k=textureLod(word,vec2(u*.5+.5,.5-v*.5),2.).r; r=mix(r, vec2(v*reliefH+k*.03+.035*s*sin(u*11.+T*9.+v*3.), k*.12), relief); }
  return r;
}
vec2 put(float u){ vec2 p=at(u,hv,id); float k=1./(1.-p.y*.5); deep=p.y; return vec2(u*1.28*mix(1.,k,.35)+look.x*p.y*.25, (p.x*k+look.y*p.y*.3)*scale+cy); }
void main(){ id=float(gl_InstanceID); hv=id/(N-1.)*2.-1.; hu=a.x*2.1-1.05; side=a.y; calm=w[3]*(1.-smoothstep(.02,.4,voice(hu)));
  vec2 q=put(hu+.004), p=put(hu), d=normalize((q-p)*res+vec2(1e-5,0.)); gl_Position=vec4(p+vec2(-d.y,d.x)*side*2.*wide*dpr/res,0.,1.); }`;
const FS = `#version 300 es
precision highp float; in float side, hu, hv, deep, id, calm; out vec4 o;
uniform float T, birth, relief, tint, wide, room, w[5]; uniform vec3 ca, cb, tone; uniform sampler2D word;
float rnd(float n){ return fract(sin(n*91.17)*47453.5); }
void main(){
  float px=side*wide, core=exp(-px*px*.8), halo=exp(-px*px*.16)*.13, r=rnd(id+1.);
  float mixer=clamp(.5+.38*hv+.45*sin(hu*1.7+T*.12)+(r-.5)*.3,0.,1.); vec3 c=mix(mix(ca,cb,mixer),tone,tint);
  float lit=(.2+.16*r)*(1.+deep*2.2)*(1.-.75*smoothstep(.75,1.05,abs(hu)));
  float run=pow(fract(-hu*.5+T*(.05+.09*r)+r*7.),16.)*step(.8,rnd(id*3.+5.));
  lit=(lit+run*.4+w[3]*.1)*room*(1.-.72*calm);
  float k=texture(word,vec2(hu*.5+.5,.5-hv*.5)).r, spell=.07*smoothstep(1.,.35,abs(hv))*smoothstep(1.,.5,abs(hu))+k*1.05; lit=mix(lit,spell,relief);
  float head=mix(-1.1,1.1,birth); lit*=smoothstep(head,head-.03,hu); if(birth<1.) lit+=exp(-abs(hu-head)*42.)*.5*step(hu,head+.02);
  o=vec4(mix(c,vec3(1),core*.18*clamp(lit,0.,1.))*(core+halo)*lit,1.);
}`;
const BV = '#version 300 es\nlayout(location=0) in vec2 a; out vec2 p; void main(){ p=a; gl_Position=vec4(a,0.,1.); }';
const BF = `#version 300 es
precision highp float; in vec2 p; out vec4 o; uniform vec3 sa, sb, ca, tone; uniform float cy, tint;
void main(){ vec3 c=mix(sb,sa,smoothstep(-1.,1.,p.y)); float d=length(vec2(p.x*.55,(p.y-cy)*1.25)); c+=mix(ca,tone,tint)*exp(-d*d*3.2)*.085;
  c+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/200.; o=vec4(c,1.); }`;

class Wave {
  constructor(canvas, gl) {
    const x = gl.getExtension('WEBGL_debug_renderer_info'), slow = /swiftshader|llvmpipe|softpipe|software|basic render/i.test(String(gl.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : gl.RENDERER))), small = innerWidth < 760;
    Object.assign(this, { cv: canvas, gl, slow, N: slow ? 40 : small ? 64 : 96, M: slow ? 120 : small ? 260 : 520, wide: 5, fine: slow ? .5 : 1, t: 40, level: 0, near: 0, spec: new Float32Array(33), mode: 'idle', birth: 0, relief: 0, tint: 0, tone: [1, 1, 1], look: [0, 0], want: [0, 0], cy: 0, scale: 1, word: '', until: 0, seen: true, last: 0 });
    this.w = MODES.map((_, i) => i ? 0 : 1); this.setup(); this.dye();
    canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); this.dead = true; }); canvas.addEventListener('webglcontextrestored', () => { this.setup(); this.dead = false; if (this.word) this.spell(); });
    new ResizeObserver(() => { this.size(); this.draw(); }).observe(canvas); this.size();
    new IntersectionObserver((e) => { this.seen = e[e.length - 1].isIntersecting; }).observe(canvas);
  }
  /** The colours come from the style sheet, so they are the ones he has at this hour. */
  dye() { const s = getComputedStyle(this.cv), c = (n) => rgb(s.getPropertyValue(n)); this.sky = [c('--tj-sky'), c('--tj-ground')]; this.light = [c('--tj-light'), c('--tj-glow')]; }
  setup() {
    const gl = this.gl, prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const q = gl.createShader(t); gl.shaderSource(q, s); gl.compileShader(q); if (!gl.getShaderParameter(q, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(gl.getShaderInfoLog(q)); gl.attachShader(p, q); } gl.linkProgram(p); const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = gl.getUniformLocation(p, n); } return { p, u }; };
    this.line = prog(VS, FS); this.back = prog(BV, BF);
    const strip = new Float32Array(this.M * 4); for (let i = 0; i < this.M; i++) strip.set([i / (this.M - 1), -1, i / (this.M - 1), 1], i * 4);
    const make = (d) => { const a = gl.createVertexArray(); gl.bindVertexArray(a); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); return a; };
    this.strip = make(strip); this.quad = make(new Float32Array([-1, -1, 3, -1, -1, 3]));
    this.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4)); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE);
  }
  size() { const r = this.dpr = Math.min(devicePixelRatio || 1, 2) * this.fine, w = Math.max(2, Math.round(this.cv.clientWidth * r)), h = Math.max(2, Math.round(this.cv.clientHeight * r)); if (this.cv.width !== w || this.cv.height !== h) { this.cv.width = w; this.cv.height = h; if (this.word) this.spell(); } }
  set(mode) { this.mode = mode; this.hue = TONES[mode]; if (mode === 'listening') this.until = 0; }
  /** The threads rise and spell a word or a number. */
  show(text, ms) { this.word = text; this.until = performance.now() + ms; this.spell(); }
  spell() {
    const W = 1536, H = Math.max(64, Math.round(W * .46 * this.scale * this.cv.height / (this.cv.width * 1.02))), c = this.pad ||= document.createElement('canvas'), x = c.getContext('2d', { willReadFrequently: true }); c.width = W; c.height = H; x.fillStyle = '#000'; x.fillRect(0, 0, W, H);
    const font = (s) => { x.font = `800 ${s}px Gabarito, "Arial Black", sans-serif`; }; let s = H * .74; font(s); const wide = x.measureText(this.word).width; if (wide > W * .74) font(s *= W * .74 / wide);
    const m = x.measureText(this.word), gl = this.gl; x.fillStyle = '#fff'; x.textAlign = 'center'; x.fillText(this.word, W / 2, H / 2 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
    gl.bindTexture(gl.TEXTURE_2D, this.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.generateMipmap(gl.TEXTURE_2D);
  }
  step(dt) {
    const go = (rate) => still.matches ? 1 : 1 - Math.exp(-dt * rate); if (!still.matches) this.t += dt; this.birth = Math.min(1, this.birth + (still.matches ? 1 : dt / 1.8));
    MODES.forEach((m, i) => { this.w[i] += ((m === this.mode ? 1 : 0) - this.w[i]) * go(5.5); });
    this.relief += ((performance.now() < this.until ? 1 : 0) - this.relief) * go(4.2);
    this.tint += ((this.hue ? .86 : 0) - this.tint) * go(6); if (this.hue) this.tone = this.tone.map((c, i) => c + (this.hue[i] - c) * go(this.tint < .1 ? 60 : 7));
    for (const k of [0, 1]) this.look[k] += (this.want[k] - this.look[k]) * go(2.5); this.near += (this.level - this.near) * go(18);
  }
  draw() {
    if (this.dead || !this.line) return; const { gl, cv, line, back } = this, U = line.u, B = back.u;
    gl.viewport(0, 0, cv.width, cv.height); gl.disable(gl.BLEND); gl.useProgram(back.p); gl.uniform3fv(B.sa, this.sky[0]); gl.uniform3fv(B.sb, this.sky[1]); gl.uniform3fv(B.ca, this.light[1]); gl.uniform3fv(B.tone, this.tone); gl.uniform1f(B.cy, this.cy); gl.uniform1f(B.tint, this.tint); gl.bindVertexArray(this.quad); gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.useProgram(line.p); gl.bindTexture(gl.TEXTURE_2D, this.tex);
    for (const [k, v] of Object.entries({ T: this.t, N: this.N, lvl: this.near, birth: this.birth, reliefH: .46, relief: this.relief, scale: this.scale, cy: this.cy, tint: this.tint, dpr: this.dpr, wide: this.wide, room: Math.max(.34, Math.min(1, Math.pow(cv.height / this.dpr * this.scale / this.N / 8, .8))) })) if (U[k]) gl.uniform1f(U[k], v);
    gl.uniform1fv(U.w, this.w); gl.uniform1fv(U.spec, this.spec); gl.uniform2f(U.res, cv.width, cv.height); gl.uniform2fv(U.look, this.look); gl.uniform3fv(U.ca, this.light[0]); gl.uniform3fv(U.cb, this.light[1]); gl.uniform3fv(U.tone, this.tone);
    gl.bindVertexArray(this.strip); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, this.M * 2, this.N);
  }
  /** At rest 30 pictures a second, and none at all out of sight. With "less movement" he only changes when something happens. */
  run() {
    const tick = (n) => {
      requestAnimationFrame(tick); if (document.hidden || !this.seen) { this.last = n; return; }
      const rest = this.mode === 'idle' && !this.until && this.relief < .01 && this.birth === 1, gap = this.slow ? 1000 / (rest ? 8 : 15) : rest ? 1000 / 30 : 0; if (n - this.last < gap - 2) return;
      const dt = Math.min(.1, (n - this.last) / 1000); this.last = n; if (this.until && n > this.until + 1500) this.until = 0; this.before?.();
      const key = this.mode + (n < this.until) + this.cv.width + this.sky[0]; if (still.matches && this.key === key) return; this.key = key; this.step(dt); this.draw();
    }; requestAnimationFrame(tick);
  }
}

const stage = document.querySelector('[data-tijarvis]'), $ = (s) => stage.querySelector(s);
if (stage) {
  const canvas = $('canvas'), you = $('[data-you]'), him = $('[data-him]'), box = $('[data-box]'), yes = $('[data-ask]'), mute = $('[data-mute]'), wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const paint = () => { const h = new Date().getHours(); stage.dataset.hour = h >= 5 && h < 11 ? 'morning' : h >= 11 && h < 17 ? 'afternoon' : h >= 17 && h < 21 ? 'evening' : 'night'; };
  paint(); let wave = null, turn = 0, sound = null, playing = null, silent = false; const clips = new Map();
  try { const gl = canvas.getContext('webgl2', { antialias: false, alpha: false, powerPreference: 'low-power' }); if (gl) { wave = new Wave(canvas, gl); const place = () => { const r = stage.getBoundingClientRect(), b = $('[data-wave]').getBoundingClientRect(); wave.cy = 1 - 2 * (b.top - r.top + b.height / 2) / r.height; wave.scale = Math.min(1, b.height / r.height * 1.5); }; place(); new ResizeObserver(place).observe(stage); wave.run(); } } catch (e) { wave = null; console.warn('TiJarvis:', e.message); }
  stage.classList.toggle('is-live', !!wave); setInterval(() => { const h = stage.dataset.hour; paint(); if (h !== stage.dataset.hour) wave?.dye(); }, 60000);
  if (wave) addEventListener('pointermove', (e) => { wave.want = [(e.clientX / innerWidth - .5) * .9, (.5 - e.clientY / innerHeight) * .7]; }, { passive: true });

  const bins = new Uint8Array(256), quiet = () => { if (wave) for (let i = 0; i < 33; i++) wave.spec[i] *= .86; };
  if (wave) wave.before = () => {
    if (!playing) return quiet();
    if (!playing.ear) { const t = performance.now() / 1000; for (let i = 0; i < 33; i++) wave.spec[i] = Math.max(0, Math.sin(t * 9 + i * .5) * .3 + Math.sin(t * 5.3 - i * .31) * .3) * Math.exp(-i / 16); return; }
    playing.ear.getByteFrequencyData(bins); for (let i = 0; i < 33; i++) { const a = Math.floor(2 + i * 1.6 + i * i * .035), v = bins[a] / 255; wave.spec[i] = Math.max(v * v * 1.25, wave.spec[i] * .8); }
  };
  const clip = async (k) => { if (!clips.has(k)) clips.set(k, fetch(`/assets/audio/tijarvis/${k}-${document.documentElement.lang.slice(0, 2)}.mp3`).then((r) => { if (!r.ok) throw new Error(k); return r.arrayBuffer(); }).then((b) => sound.decodeAudioData(b)).catch(() => { clips.delete(k); return null; })); return clips.get(k); };
  const hush = () => { try { playing?.src?.stop(); } catch { /* already over */ } playing = null; };
  /** His voice, or without sound the same time in silence. */
  const speak = async (k, text, mine) => {
    const b = silent || !sound ? null : await Promise.race([clip(k), wait(2500).then(() => null)]); if (mine !== turn) return; him.textContent = text; wave?.set('speaking');
    if (!b || silent) { const p = playing = {}; await wait(900 + text.length * 45); if (playing === p) playing = null; return; }
    const src = sound.createBufferSource(), ear = sound.createAnalyser(); ear.fftSize = 512; ear.smoothingTimeConstant = .55; src.buffer = b; src.connect(ear).connect(sound.destination); const p = playing = { src, ear }; src.start();
    await Promise.race([new Promise((r) => { src.onended = r; }), wait(b.duration * 1000 + 400)]); if (playing === p) playing = null;
  };
  const say = async (b) => {
    const mine = ++turn, over = () => mine !== turn, words = b.dataset.say.split(' '); hush(); yes.hidden = true; box.querySelectorAll('button[data-say]').forEach((x) => x.classList.toggle('is-on', x === b));
    if (!silent && !sound) try { sound = new AudioContext(); } catch { sound = null; } sound?.resume?.(); if (sound) clip(b.dataset.clip);
    him.textContent = ''; wave?.set('listening');
    for (let i = 0; i < words.length; i++) { you.textContent = words.slice(0, i + 1).join(' '); if (wave) wave.level = .35 + .5 * Math.abs(Math.sin(i * 2.3 + 1)); await wait(still.matches ? 0 : 190); if (over()) return; }
    if (wave) wave.level = 0; await wait(260); if (over()) return; wave?.set('thinking'); await wait(620); if (over()) return;
    if (b.dataset.show) setTimeout(() => { if (!over()) wave?.show(b.dataset.show, 2600); }, 500);
    await speak(b.dataset.clip, b.dataset.he, mine); if (over()) return;
    if (b.dataset.asks !== undefined) { wave?.set('asking'); yes.hidden = false; } else wave?.set('idle');
  };
  box.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; if (b === mute) { silent = !silent; mute.setAttribute('aria-pressed', String(silent)); if (silent && playing?.src) hush(); return; } if (b.dataset.say) say(b); });
  $('[data-play]')?.addEventListener('click', () => box.querySelector('button[data-say]').click());
}

// "Watch it in the film" starts the film at that moment.
const film = document.querySelector('[data-film]'), cover = document.querySelector('[data-cover]');
const uncover = () => { if (cover) cover.hidden = true; };
if (film && cover) {
  cover.hidden = false;
  cover.addEventListener('click', () => { uncover(); film.focus({ preventScroll: true }); film.play().catch(() => { /* the person presses play */ }); });
  film.addEventListener('play', uncover);
}
if (film) document.addEventListener('click', (e) => {
  const a = e.target.closest('a[data-at]'); if (!a) return; e.preventDefault(); uncover(); const at = Number(a.dataset.at), go = () => { film.currentTime = at; };
  if (film.readyState > 0) go(); else { film.addEventListener('loadedmetadata', go, { once: true }); film.preload = 'metadata'; }
  film.scrollIntoView({ behavior: still.matches ? 'auto' : 'smooth', block: 'center' }); film.focus({ preventScroll: true }); film.play().catch(() => { /* the person presses play */ });
});

// Uji matematika/logika tahap 2b: kode ASLI dari index.html (bukan salinan), dijalankan di node/vm.
// Meliputi: TimelineRulerPolicy, ProjectDurationPolicy, easing per-keyframe efek,
// sanitizeClip (efx keyframes + grup), smBakeV, dan helper grup OMSGroups.
const fs = require('fs'), vm = require('vm');
const h = fs.readFileSync(process.argv[2] || 'index.html', 'utf8');
const js = [...h.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(x => x[1]).join('\n');
function cut(a, b) { const i = js.indexOf(a), j = js.indexOf(b, i); if (i < 0 || j < 0) throw Error('marker ' + a); return js.slice(i, j) }
const code =
  'var clamp=function(v,a,b){return Math.min(b,Math.max(a,v))};' +
  'var GROUP_MODES=["group","mask","exclude"];' +
  'var state={fps:30,duration:10,time:0};' +
  'var clips=[];' +
  'var updateDurationUI=function(){};' +
  'var kfValues=function(g,t){return {opacity:g.opacity==null?1:g.opacity,x:0,y:0,scaleX:1,scaleY:1,rotation:0}};' +
  cut('function cubicBezier', '/* ----- marker timeline') +
  cut('function efxValue', 'function pixelFxFor') +
  cut('var smRulerPolicy={', 'function smViewportFit') +
  cut('var smDurationPolicy={', 'function smReconcileDuration') +
  cut('function smBakeV', 'function smUngroup') +
  cut('function smGroupById', 'function smGroupViewRows');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(code + ';this.R=smRulerPolicy;this.D=smDurationPolicy;this.E=EASINGS;this.ev=efxValue;this.san=sanitizeClip;this.bake=smBakeV;this.chain=smGroupChain;this.active=smGroupActive;this.sub=smGroupSubtree;this.mem=smGroupMembers;', ctx);
let fail = 0;
function eq(n, a, b, tol = 1e-3) { const ok = Math.abs(a - b) <= tol; if (!ok) fail++; console.log((ok ? 'PASS' : 'FAIL'), n, a, b) }
function ok(n, c, info = '') { if (!c) fail++; console.log((c ? 'PASS' : 'FAIL'), n, info) }
const R = ctx.R, D = ctx.D, E = ctx.E;

// ---------- TimelineRulerPolicy (OM: target 58px, pilihan [1,2,5,10,...]) ----------
eq('ruler step 46px -> 2', R.step(46), 2);
eq('ruler step 100px -> 1', R.step(100), 1);
eq('ruler step 10px -> 10', R.step(10), 10);
eq('ruler step 200px -> 1', R.step(200), 1);
eq('ruler step 8px -> 10', R.step(8), 10);
eq('ruler step 58px -> 1', R.step(58), 1);
eq('ruler step 30px -> 2', R.step(30), 2);
eq('ruler step 5px -> 15', R.step(5), 15);
eq('frameStride 46px/30fps -> 2', R.frameStride(46, 30), 2);
eq('frameStride 100px/30fps -> 1', R.frameStride(100, 30), 1);
eq('frameStride 46px/60fps -> 4', R.frameStride(46, 60), 4);
eq('frameStride 0px -> fps', R.frameStride(0, 30), 30);
eq('wheelZoom 46 dy=-100', R.wheelZoom(46, -100), 46 * Math.exp(0.25), 1e-6);
eq('wheelZoom 46 dy=100', R.wheelZoom(46, 100), 46 * Math.exp(-0.25), 1e-6);
eq('pinchZoom 46 x2 -> 92', R.pinchZoom(46, 2), 92);
eq('clampZoom 200 -> 110', R.clampZoom(200), 110);
eq('clampZoom 5 -> 14', R.clampZoom(5), 14);
eq('snapTime 0.51 @30fps -> 0.5', R.snapTime(0.51), 0.5);
eq('snapTime 0 -> 0', R.snapTime(0), 0);
eq('ruler label 75s -> 1:15', R.label(75) === '1:15' ? 1 : 0, 1);
eq('ruler label 45s -> 45s', R.label(45) === '45s' ? 1 : 0, 1);

// ---------- ProjectDurationPolicy ----------
const clips = ctx.clips; // sandbox clips array (shared reference via vm context)
function setClips(arr) { clips.length = 0; arr.forEach(c => clips.push(c)); }
setClips([
  { type: 'text', start: 0, duration: 3, hidden: false },
  { type: 'camera', start: 0, duration: 20, hidden: false },
  { type: 'shape', start: 2, duration: 4, hidden: true },
]);
eq('contentEnd abaikan kamera & hidden -> 3', D.contentEnd(), 3);
eq('effectiveDuration 3', D.effectiveDuration(), 3);
ctx.state.duration = 10;
ok('reconcile 10 -> 3', D.reconcile('test') === true && ctx.state.duration === 3, ctx.state.duration);
ok('reconcile kedua tidak berubah', D.reconcile('test') === false);
setClips([{ type: 'group', start: 0, duration: 20, hidden: false }]);
eq('contentEnd hanya grup -> null', D.contentEnd(), null);
ok('reconcile kontrol saja tidak berubah', D.reconcile('test') === false && ctx.state.duration === 3);
setClips([]);
eq('contentEnd kosong -> null', D.contentEnd(), null);
setClips([
  { type: 'text', start: 0.5, duration: 2.333, hidden: false },
  { type: 'shape', start: 4.9, duration: 0.05, hidden: false },
]);
eq('contentEnd 4.95', D.contentEnd(), 4.95);
eq('effectiveDuration dibulatkan ke ms -> 4.95', D.effectiveDuration(), 4.95);
setClips([{ type: 'video', start: 0, duration: 0, hidden: false }]);
eq('contentEnd durasi 0 -> null', D.contentEnd(), null);
setClips([{ type: 'text', start: -2, duration: 5, hidden: false }]);
eq('contentEnd start negatif dijepit -> 5', D.contentEnd(), 5);

// ---------- efxValue: easing per-keyframe efek (kiri) ----------
const c = { easing: 'linear' };
eq('efx hold di tengah segmen -> 0', ctx.ev({ val: 0, keyframes: [{ t: 0, v: 0, easing: 'hold' }, { t: 1, v: 100 }] }, c, 0.5), 0);
eq('efx hold di akhir -> 100', ctx.ev({ val: 0, keyframes: [{ t: 0, v: 0, easing: 'hold' }, { t: 1, v: 100 }] }, c, 1), 100);
eq('efx bezier key [0,0,1,1] di tengah -> 100', ctx.ev({ val: 0, keyframes: [{ t: 0, v: 0, easing: 'bezier', bezier: [0, 0, 1, 1] }, { t: 2, v: 200 }] }, c, 1), 100);
eq('efx tanpa easing key -> easing klip linear -> 100', ctx.ev({ val: 0, keyframes: [{ t: 0, v: 0 }, { t: 2, v: 200 }] }, c, 1), 100);
eq('efx tanpa keyframes -> val', ctx.ev({ val: 42 }, c, 1), 42);
eq('efx clamp sebelum key pertama', ctx.ev({ val: 0, keyframes: [{ t: 1, v: 7 }, { t: 2, v: 9 }] }, c, 0.2), 7);

// ---------- sanitizeClip: efx keyframes + grup ----------
const s1 = ctx.san({ easing: 'linear', effects: [{ id: 'gblur', val: 5, keyframes: [{ t: 0, v: 10 }, { t: 'x', v: 5 }, { t: 1, v: NaN }, { t: 0, v: 99 }, { t: 2, v: 20, easing: '??', bezier: [1, 2] }] }] });
ok('sanitize efx: hanya entri valid tersisa', s1.effects[0].keyframes.length === 2, JSON.stringify(s1.effects[0].keyframes));
ok('sanitize efx: duplikat t=0 dipertahankan yang pertama', s1.effects[0].keyframes[0].v === 10);
ok('sanitize efx: easing/bezier tak dikenal dihapus', s1.effects[0].keyframes[1].easing === undefined && s1.effects[0].keyframes[1].bezier === undefined);
const s2 = ctx.san({ easing: 'linear', type: 'group', groupMode: 'nope', groupId: 'abc', effects: [{ id: 'x', keyframes: 'bukan-array' }] });
ok('sanitize grup: mode tak dikenal -> group', s2.groupMode === 'group');
ok('sanitize grup: groupId dipertahankan', s2.groupId === 'abc');
ok('sanitize efx: keyframes bukan array dihapus', s2.effects[0].keyframes === undefined);
const s3 = ctx.san({ easing: 'linear', effects: [{ id: 'x', keyframes: [{ t: 0, v: 1 }] }] });
ok('sanitize efx lama {t,v} tidak berubah', s3.effects[0].keyframes.length === 1 && s3.effects[0].keyframes[0].v === 1);

// ---------- smBakeV ----------
const v1 = { x: 10, y: 0, scaleX: 1, scaleY: 1, rotation: 0, opacity: 1 };
ctx.bake(v1, { x: 5, y: 0, scaleX: 2, scaleY: 2, rotation: 90, opacity: 0.5 });
eq('bake x (rot 90, skala 2)', v1.x, 5);
eq('bake y (rot 90, skala 2)', v1.y, 20);
eq('bake rotasi', v1.rotation, 90);
eq('bake skala', v1.scaleX, 2);
eq('bake opacity', v1.opacity, 0.5);
const v2 = { x: 3, y: 4, scaleX: 1, scaleY: 1, rotation: 10, opacity: 1 };
ctx.bake(v2, { x: 0, y: 0, scaleX: 1, scaleY: 1, rotation: 0, opacity: 1 });
eq('bake identitas x', v2.x, 3); eq('bake identitas y', v2.y, 4); eq('bake identitas rot', v2.rotation, 10);
const v3 = { x: 0, y: 0, scaleX: 1, scaleY: 1, rotation: 0, opacity: 0.8 };
ctx.bake(v3, { x: 100, y: -50, scaleX: 1, scaleY: 1, rotation: 180, opacity: 0.5 });
eq('bake translasi 180 x', v3.x, 100); eq('bake translasi 180 y', v3.y, -50); eq('bake opacity 0.8*0.5', v3.opacity, 0.4);
const v4 = { x: 10, y: 10, scaleX: 1, scaleY: 1, rotation: 0, opacity: 1 };
ctx.bake(v4, { x: 0, y: 0, scaleX: 2, scaleY: 1, rotation: 90, opacity: 1 });
eq('bake asimetris skala-then-rotasi x', v4.x, -10); eq('bake asimetris skala-then-rotasi y', v4.y, 20);

// ---------- helper grup ----------
setClips([
  { id: 1, type: 'group', start: 0, duration: 10, hidden: false },
  { id: 2, type: 'shape', groupId: 1, start: 1, duration: 3, hidden: false },
  { id: 3, type: 'group', groupId: 1, start: 0, duration: 10, hidden: false },
  { id: 4, type: 'shape', groupId: 3, start: 2, duration: 2, hidden: false },
]);
const byId = id => clips.find(c => c.id === id);
ok('chain bersarang [1,3]', JSON.stringify(ctx.chain(byId(4)).map(g => g.id)) === '[1,3]', JSON.stringify(ctx.chain(byId(4)).map(g => g.id)));
ok('chain anggota langsung [1]', JSON.stringify(ctx.chain(byId(2)).map(g => g.id)) === '[1]');
ok('active di dalam rentang', ctx.active(byId(4), 5) === true);
ok('tidak aktif di luar rentang grup', ctx.active(byId(4), 11) === false);
ok('subtree grup berisi 4 klip', ctx.sub(byId(1)).length === 4);
byId(3).hidden = true;
ok('grup tersembunyi menyembunyikan anggota', ctx.active(byId(4), 5) === false);
byId(3).hidden = false;
ok('anggota grup 1 ada 2', ctx.mem(byId(1)).length === 2);
ok('klip tanpa grup: chain kosong', ctx.chain({ id: 9, groupId: null }).length === 0);

console.log(fail ? ('GAGAL ' + fail) : 'SEMUA LULUS');
process.exit(fail ? 1 : 0);

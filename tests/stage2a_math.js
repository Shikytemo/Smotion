// Uji matematika easing: mengeksekusi kode ASLI dari index.html (cubicBezier, EASINGS, kfEase), bukan salinan.
const fs=require('fs'),vm=require('vm');
const h=fs.readFileSync(process.argv[2]||'index.html','utf8');
const js=[...h.matchAll(/<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g)].map(x=>x[1]).join('\n');
function cut(a,b){const i=js.indexOf(a),j=js.indexOf(b,i);if(i<0||j<0)throw Error('marker '+a);return js.slice(i,j)}
const code='var clamp=function(v,a,b){return Math.min(b,Math.max(a,v))};var state={fps:30};'+
 cut('function cubicBezier','function sanitizeClip')+cut('function smOkBezier','/* ----- marker timeline')
 ;
const ctx={};vm.createContext(ctx);vm.runInContext(code+';this.E=EASINGS;this.kfEase=kfEase;this.cb=cubicBezier;this.san=smSanSpring;',ctx);
let fail=0;function eq(n,a,b,tol=1e-3){const ok=Math.abs(a-b)<=tol;if(!ok)fail++;console.log((ok?'PASS':'FAIL'),n,a.toFixed(5),b.toFixed(5))}
const E=ctx.E;
// invarian umum: tepi 0/1
for(const k of Object.keys(E)){eq(k+'(0)',E[k](0,{}),0);}
for(const k of ['linear','ease-in','ease-out','ease-in-out','bounce','bezier','overshoot','hold'])eq(k+'(1)',E[k](1,{}),1);
// hold: 0 sebelum akhir segmen
eq('hold(.999)',E.hold(.999),0);
// overshoot: melampaui 1 lalu kembali; nilai puncak > 1
let mx=0;for(let t=0;t<=1;t+=.01)mx=Math.max(mx,E.overshoot(t));console.log(mx>1.05?'PASS':'FAIL','overshoot puncak',mx.toFixed(3));if(!(mx>1.05))fail++;
// overshoot cocok dengan referensi bisection independen
function ref(x,x1,y1,x2,y2){let lo=0,hi=1,t=x;for(let i=0;i<40;i++){t=(lo+hi)/2;const bx=3*(1-t)*(1-t)*t*x1+3*(1-t)*t*t*x2+t*t*t;if(bx<x)lo=t;else hi=t}return 3*(1-t)*(1-t)*t*y1+3*(1-t)*t*t*y2+t*t*t}
for(const t of [0.1,0.25,0.5,0.75,0.9])eq('overshoot ref '+t,E.overshoot(t),ref(t,.18,.86,.28,1.32),2e-3);
// spring: nilai dari rumus OM underdamped (referensi tulis tangan) dan konvergen ke ~1
function omSpring(t,k,c,m){const w0=Math.sqrt(k/m),z=c/(2*Math.sqrt(k*m));const wd=w0*Math.sqrt(1-z*z);return 1-Math.exp(-z*w0*t)*(Math.cos(wd*t)+(z*w0/wd)*Math.sin(wd*t))}
for(const t of [0.05,0.2,0.5,1])eq('spring default '+t,E.spring(t,{}),omSpring(t,130,13,1));
for(const t of [0.1,0.4])eq('spring k=300,c=8 '+t,E.spring(t,{spring:{stiffness:300,damping:8,mass:1}}),omSpring(t,300,8,1));
// referensi independen: integrasi numerik RK4 dari x'' = -(k/m)(x-1) - (c/m)x', x(0)=0, v(0)=0
function ode(t,k,c,m){let x=0,v=0;const n=20000,dt=t/n;const f=(x,v)=>[v,-(k/m)*(x-1)-(c/m)*v];for(let i=0;i<n;i++){const a=f(x,v),b=f(x+dt/2*a[0],v+dt/2*a[1]),cc=f(x+dt/2*b[0],v+dt/2*b[1]),d=f(x+dt*cc[0],v+dt*cc[1]);x+=dt/6*(a[0]+2*b[0]+2*cc[0]+d[0]);v+=dt/6*(a[1]+2*b[1]+2*cc[1]+d[1])}return x}
for(const [k,c,m] of [[130,13,1],[20,13,1],[169,26,1],[169,60,1],[400,60,5],[300,8,1],[50,2,2]])for(const t of [0.1,0.5,1])eq('spring vs ODE k'+k+' c'+c+' m'+m+' t'+t,E.spring(t,{spring:{stiffness:k,damping:c,mass:m}}),ode(t,k,c,m),2e-3);
// nilai 0/NaN jatuh ke default (damping 13, massa 1) dan nilai di luar rentang di-clamp: sama dgn sanitizeEaseSpec OM
eq('spring ekstrem: k=-5->20, c=0->13, m=0->1',E.spring(.5,{spring:{stiffness:-5,damping:0,mass:0}}),ode(.5,20,13,1),2e-3);
eq('spring ekstrem atas: k=9999->400, c=999->60 (overdamped), m=99->5',E.spring(.5,{spring:{stiffness:9999,damping:999,mass:99}}),E.spring(.5,{spring:{stiffness:400,damping:60,mass:5}}));
eq('spring diklamp bawah: c=0.2 -> 1',E.spring(.3,{spring:{stiffness:130,damping:0.2,mass:1}}),E.spring(.3,{spring:{stiffness:130,damping:1,mass:1}}));
// redaman kritis & lebih: monoton naik tanpa overshoot, tidak NaN
for(const d of [26,60]){let prev=-1,ok=true;for(let t=0;t<=1;t+=.02){const v=E.spring(t,{spring:{stiffness:169,damping:d,mass:1}});if(!isFinite(v)||v<prev-1e-9||v>1+1e-9)ok=false;prev=v}console.log(ok?'PASS':'FAIL','spring damping',d,'monoton & <=1');if(!ok)fail++}
// kfEase: per-key mengalahkan klip; tanpa per-key pakai klip
const c={easing:'linear',bezier:[.42,0,.58,1]};
eq('kfEase fallback klip',ctx.kfEase(c,{},.3),.3);
eq('kfEase per-key hold',ctx.kfEase(c,{easing:'hold'},.7),0);
eq('kfEase per-key tak dikenal -> klip',ctx.kfEase(c,{easing:'??'},.3),.3);
eq('kfEase bezier key',ctx.kfEase(c,{easing:'bezier',bezier:[0,0,1,1]},.4),.4,2e-3);
// nilai nol / sanitasi
eq('san stiff NaN->130',ctx.san({stiffness:'x'}).stiffness,130);
console.log(fail?('GAGAL '+fail):'SEMUA LULUS');process.exit(fail?1:0);

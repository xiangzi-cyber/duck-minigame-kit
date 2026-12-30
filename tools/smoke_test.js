// 冒烟测试（不用浏览器）：用 node 跑模板/游戏源码，检查能启动、Agent 口子能打完一局、没有报错。
// 用法：node smoke_test.js <src.html 或 打包后的 index.html> [最多步数]
// 原理：给 canvas、window 做最小的假对象，地址带 #dev，然后反复 act('TAP')（游戏有别的指令就改 CMD）。
const fs = require('fs'); const file = process.argv[2]; const MAX = +(process.argv[3] || 2000); const CMD = process.env.CMD || 'TAP';
const html = fs.readFileSync(file, 'utf8');
const js = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n').replace('__ASSETS__', '{}');
const noop = () => {}; const ctx = new Proxy({}, { get: (t, k) => k === 'measureText' ? (s => ({ width: String(s).length * 10 })) : (k in t ? t[k] : (k === 'createLinearGradient' || k === 'createRadialGradient' ? () => ({ addColorStop: noop }) : noop)), set: (t, k, v) => (t[k] = v, true) });
const canvas = () => ({ width: 540, height: 960, style: {}, getContext: () => ctx, addEventListener: noop, getBoundingClientRect: () => ({ left: 0, top: 0, width: 540, height: 960 }) });
let raf = []; const store = {};
global.window = { devicePixelRatio: 2, innerWidth: 540, innerHeight: 960, addEventListener: noop };
global.document = { getElementById: id => id === 'c' ? cv : { style: {} }, createElement: () => canvas(), title: '', fonts: null };
const cv = canvas();
global.location = { hash: '#dev' }; try { Object.defineProperty(globalThis, 'navigator', { value: { language: 'zh-CN' }, configurable: true }); } catch (e) {}
global.localStorage = { getItem: k => store[k] ?? null, setItem: (k, v) => store[k] = v };
global.Image = function () {}; global.requestAnimationFrame = f => raf.push(f); global.setTimeout = noop;
Object.assign(window, { localStorage, location, document });
try { eval(js); } catch (e) { console.error('❌ 启动报错：', e.message); process.exit(1); }
const G = window.game; if (!G) { console.error('❌ #dev 下没有 window.game'); process.exit(1); }
let t = 0; const tick = n => { for (let i = 0; i < n; i++) { const q = raf; raf = []; t += 16.7; q.forEach(f => f(t)); } };
Promise.resolve().then(() => {
  try {
    tick(3); console.log('start', JSON.stringify(G.start(42)));
    let steps = 0; while (steps < MAX) { const b = G.brief(); if (b.phase !== 'play') break; G.act(CMD); tick(20); steps++; }
    tick(30); console.log('result', JSON.stringify(G.result()), 'steps', steps);
    console.log('✅ 冒烟测试通过'); process.exit(0);
  } catch (e) { console.error('❌ 运行报错：', e.stack); process.exit(1); }
});

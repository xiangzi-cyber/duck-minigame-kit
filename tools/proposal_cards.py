#!/usr/bin/env python3
"""方案卡生成器（duck-minigame-kit · 第 0B 步「定方向」）

用法：
  python3 tools/proposal_cards.py 方案卡.json 输出文件夹 [--font 字体.ttf]

方案卡.json 的写法见 templates/方案卡_示例.json。
- 3 个方案，推荐的那个 "recommend": true，出精美版（多张截图 + 是什么游戏 / 和同类的关系 / 设定 / 怎么玩 / 看点工期）
- 备选的出简版（1–2 张图或草图 + 怎么玩 + 好在哪 / 问题 + 进度工期）
- 另出一张总览：三个方案并排 + 推荐理由
图片路径相对于 json 所在文件夹。需要 playwright（pip install playwright && playwright install chromium）。
"""
import json, sys, html, asyncio, argparse
from pathlib import Path

CSS = """
@font-face{font-family:Z;src:url(FONT)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;background:#7E3BC4;font-family:Z,"PingFang SC",sans-serif;color:#2D1B4E;
 background-image:radial-gradient(rgba(255,255,255,.08) 2px,transparent 2px);background-size:34px 34px;padding:40px 52px 30px}
.title{display:flex;justify-content:space-between;align-items:center;gap:20px}
.t{font-size:56px;color:#fff;-webkit-text-stroke:10px #1B1230;paint-order:stroke fill;text-shadow:4px 6px 0 #1B1230}
.tag{background:#FFD23F;border:5px solid #1B1230;border-radius:40px;padding:8px 24px;font-size:28px;box-shadow:3px 6px 0 #1B1230;white-space:nowrap}
.tag.alt{background:#fff}
.sub{font-size:32px;color:#FFD23F;text-align:center;margin:18px 0 26px}
.shots{display:flex;gap:16px;background:#1B1230;border:5px solid #1B1230;border-radius:30px;padding:16px;box-shadow:4px 8px 0 #1B1230}
.shots figure{flex:1;text-align:center}
.shots img{width:100%;border-radius:16px;display:block;aspect-ratio:540/590;object-fit:cover;object-position:top}
.shots figcaption{color:#FFF7E6;font-size:24px;margin-top:10px}
.plain{background:#2a1850;border:4px solid #1B1230;border-radius:24px;padding:16px;display:flex;gap:14px;justify-content:center}
.plain img{width:300px;border-radius:12px}
.sketch{width:620px;height:400px;border-radius:12px;background:#1a1036;color:#cfc3ee;font-size:30px;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px;line-height:1.5}
.box{background:#fff;border:5px solid #1B1230;border-radius:28px;padding:24px 34px;margin-top:24px;box-shadow:4px 8px 0 #1B1230}
.box.cream{background:#FFF7E6}
h3{font-size:34px;color:#8238C8;margin-bottom:12px}
h3.o{color:#FF8500}
p,li{font-size:27px;line-height:1.55}
ol,ul{padding-left:34px}
li::marker{color:#FF8500}
b{color:#FF8500;font-weight:normal}
.row{display:flex;gap:24px}.row .box{flex:1}
.ov .box{padding:22px}
.ov h3{font-size:28px}
.ov img,.ov .ph{width:100%;border-radius:14px;aspect-ratio:540/600;object-fit:cover;object-position:top;display:block}
.ov .ph{background:#1a1036;color:#cfc3ee;display:flex;align-items:center;justify-content:center;font-size:24px;padding:20px;text-align:center}
.ov .rec{box-shadow:0 0 0 6px #FFD23F,4px 10px 0 6px #1B1230}
.foot{text-align:center;color:#FFF7E6;font-size:24px;margin-top:22px;opacity:.9}
.small{font-size:23px;color:#6b5a86}
"""

def e(s): return html.escape(str(s or ''))
def rich(s):  # 允许 **重点** 标橙色
    out, parts = '', e(s).split('**')
    for i, p in enumerate(parts): out += f'<b>{p}</b>' if i % 2 else p
    return out
def lis(xs): return ''.join(f'<li>{rich(x)}</li>' for x in xs or [])
def img(base, p): return (base / p).resolve().as_uri()

def page(body, font): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace("FONT", font)}</style></head><body>{body}</body></html>'

def card_rich(o, base, foot):
    shots = ''.join(f'<figure><img src="{img(base,p)}"><figcaption>{e(c)}</figcaption></figure>' for p, c in zip(o.get('images', []), o.get('captions', [''] * 9)))
    return f'''<div class="title"><div class="t">方案 {e(o["key"])} · {e(o["name"])}</div><div class="tag">★ 推荐</div></div>
<div class="sub">{e(o["one_line"])}</div>
{f'<div class="shots">{shots}</div>' if shots else ''}
<div class="box"><h3>这是什么游戏</h3><p>{rich(o.get("genre"))}</p></div>
<div class="box cream"><h3 class="o">和同类游戏的关系</h3><ul>{lis(o.get("relation"))}</ul></div>
<div class="row"><div class="box"><h3>设定</h3><p>{rich(o.get("setting"))}</p></div><div class="box"><h3>怎么玩</h3><ol>{lis(o.get("how"))}</ol></div></div>
<div class="box cream" style="padding:20px 34px"><p>视频看点：{rich(o.get("highlight"))}</p><p>工期：{rich(o.get("schedule"))}　　进度：{rich(o.get("status"))}</p></div>
<div class="foot">{e(foot)}</div>'''

def card_plain(o, base, foot):
    ims = o.get('images') or []
    vis = ''.join(f'<img src="{img(base,p)}">' for p in ims) if ims else f'<div class="sketch">{e(o.get("sketch") or "示意草图待补")}</div>'
    return f'''<div class="title"><div class="t" style="font-size:52px">方案 {e(o["key"])} · {e(o["name"])}</div><div class="tag alt">备选</div></div>
<div class="sub">{e(o["one_line"])}</div>
<div class="plain">{vis}</div>
<div class="box"><h3>怎么玩</h3><ol>{lis(o.get("how"))}</ol></div>
<div class="row"><div class="box cream"><h3 class="o">好在哪</h3><ul>{lis(o.get("pros"))}</ul></div><div class="box cream"><h3 class="o">问题</h3><ul>{lis(o.get("cons"))}</ul></div></div>
<div class="box cream" style="padding:18px 34px"><p>进度：{rich(o.get("status"))}　　工期：{rich(o.get("schedule"))}</p></div>
<div class="foot">{e(foot)}</div>'''

def card_overview(d, base):
    cols = ''
    for o in d['options']:
        ims = o.get('images') or []
        pic = f'<img src="{img(base, ims[-1] if o.get("recommend") else ims[0])}">' if ims else f'<div class="ph">{e(o.get("sketch") or "")}</div>'
        cols += f'''<div class="box{' rec' if o.get('recommend') else ''}"><h3>{e(o["key"])} · {e(o["name"])}{' ★' if o.get('recommend') else ''}</h3>{pic}<p style="margin-top:10px">{e(o.get("short") or o["one_line"])}</p><p class="small">{e(o.get("status"))}</p></div>'''
    return f'''<div class="title"><div class="t" style="font-size:58px">{e(d["project"])}</div></div>
<div class="sub">{e(d.get("sub"))}</div>
<div class="row ov">{cols}</div>
<div class="box cream"><p>{rich(d.get("recommend_reason"))}</p></div>
<div class="foot">{e(d.get("footer"))}</div>'''

async def render(jobs, out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 800})
        for name, h in jobs:
            f = out / f'_{name}.html'; f.write_text(h, encoding='utf-8')
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(out / f'{name}.png'), full_page=True); f.unlink()
            print('✓', name)
        await b.close()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('spec'); ap.add_argument('out')
    ap.add_argument('--font', default=str(Path(__file__).resolve().parent.parent / 'fonts' / 'ZCOOLKuaiLe-Regular.ttf'))
    a = ap.parse_args()
    spec = Path(a.spec).resolve(); base = spec.parent; d = json.loads(spec.read_text(encoding='utf-8'))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); font = Path(a.font).resolve().as_uri()
    assert sum(1 for o in d['options'] if o.get('recommend')) == 1, '必须正好有一个 "recommend": true'
    foot = d.get('footer', '')
    jobs = [('1_总览', page(card_overview(d, base), font))]
    for i, o in enumerate(d['options'], 2):
        body = card_rich(o, base, foot) if o.get('recommend') else card_plain(o, base, d.get('footer_alt', foot))
        jobs.append((f'{i}_方案{o["key"]}_{o["name"]}', page(body, font)))
    asyncio.run(render(jobs, out))

if __name__ == '__main__': main()

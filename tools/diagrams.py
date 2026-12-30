#!/usr/bin/env python3
"""生成工具包的图解（docs/images/*.png）。
唯一数据来源：docs/workflow.json —— 人看图，Agent 读 JSON，两边永远一致。
改了流程 → 改 workflow.json → 跑 `python3 tools/diagrams.py` 重新出图。
风格：叠叠鸭品牌（紫 #8238C8、墨 #2D1B4E、黄 #FFD23F、橙 #FF8500、奶油 #FFF7E6；ZCOOL 快乐体；硬阴影、粗描边）。
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = json.load(open(os.path.join(KIT, 'docs/workflow.json'), encoding='utf-8'))
OUT = os.path.join(KIT, 'docs/images'); os.makedirs(OUT, exist_ok=True)
ZC = os.path.join(KIT, 'fonts/ZCOOLKuaiLe-Regular.ttf')
INK = (45, 27, 78); PUR = (130, 56, 200); DOT = (146, 76, 214); YEL = (255, 210, 63); ORA = (255, 133, 0)
CREAM = (255, 247, 230); WHITE = (255, 255, 255); DEEP = (90, 24, 154); LIGHT = (242, 232, 252)
GRN = (46, 160, 90); RED = (220, 70, 70); GREY = (120, 110, 140); BLUE = (46, 140, 200); PALE_Y = (255, 250, 215); PALE_O = (255, 236, 200); PALE_R = (255, 228, 228)
PH = {'前期': PUR, '制作': ORA, '后期': BLUE, '发行': GRN, '进化': DEEP}
W, H = 1920, 1080
_fc = {}
def font(s):
    if s not in _fc: _fc[s] = ImageFont.truetype(ZC, s)
    return _fc[s]
def tl(d, t, s): return d.textlength(t, font=font(s))
# ZCOOL 快乐体没有 → ✓ 这两个符号：画出来
def T(d, xy, s, font=None, fill=INK, anchor=None):
    size = font.size; parts = s.split('→')
    def seg_w(t): return d.textlength(t.replace('✓', '　'), font=font)
    aw = size * 1.1; total = sum(seg_w(t) for t in parts) + aw * (len(parts) - 1)
    x, y = xy
    if anchor == 'mm': x -= total / 2; y -= size * 0.55
    for i, t in enumerate(parts):
        if '✓' in t:
            for ch in t:
                if ch == '✓':
                    d.line((x + size * .15, y + size * .55, x + size * .4, y + size * .8, x + size * .85, y + size * .2), fill=fill, width=max(3, size // 9), joint='curve'); x += d.textlength('　', font=font)
                else: d.text((x, y), ch, font=font, fill=fill); x += d.textlength(ch, font=font)
        else:
            d.text((x, y), t, font=font, fill=fill); x += d.textlength(t, font=font)
        if i < len(parts) - 1:
            cy = y + size * .58; d.line((x + aw * .15, cy, x + aw * .75, cy), fill=fill, width=max(3, size // 10))
            d.polygon([(x + aw * .88, cy), (x + aw * .6, cy - size * .2), (x + aw * .6, cy + size * .2)], fill=fill); x += aw


def canvas(w=W, h=H):
    im = Image.new('RGBA', (w, h), CREAM + (255,)); d = ImageDraw.Draw(im)
    for y in range(30, h, 60):
        for x in range(30, w, 60): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(240, 225, 200))
    return im
def panel(w, h, fill=WHITE, r=30, border=5, shadow=9):
    L = Image.new('RGBA', (w + shadow, h + shadow), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((shadow, shadow, w + shadow - 1, h + shadow - 1), radius=r, fill=INK)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=r, fill=fill, outline=INK, width=border)
    return L
def sticker(s, size, fill, stroke=7, shadow=7):
    f = font(size); b = ImageDraw.Draw(Image.new('RGBA', (1, 1))).textbbox((0, 0), s, font=f, stroke_width=stroke)
    L = Image.new('RGBA', (b[2] - b[0] + shadow + 4, b[3] - b[1] + shadow + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((-b[0] + shadow, -b[1] + shadow), s, font=f, fill=INK, stroke_width=stroke, stroke_fill=INK)
    d.text((-b[0], -b[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=INK)
    return L
def wrap(d, text, size, maxw):
    out, cur = [], ''
    for ch in text:
        if tl(d, cur + ch, size) > maxw and cur: out.append(cur); cur = ch
        else: cur += ch
    out.append(cur); return out
def box(im, x, y, w, h, fill=WHITE, title=None, tcol=PUR, items=None, size=30, bullet='•', tsize=38):
    im.alpha_composite(panel(w, h, fill=fill), (x, y)); d = ImageDraw.Draw(im); cy = y + 22
    if title: T(d, (x + 28, cy), title, font=font(tsize), fill=tcol); cy += tsize + 16
    for it in items or []:
        for i, l in enumerate(wrap(d, it, size, w - 96)):
            if i == 0 and bullet: T(d, (x + 28, cy), bullet, font=font(size), fill=tcol)
            T(d, (x + 64, cy), l, font=font(size), fill=INK); cy += size + 10
        cy += 6
    return cy
def arrow(d, x1, y1, x2, y2, col=INK, w=8, head=22):
    d.line((x1, y1, x2, y2), fill=col, width=w); a = math.atan2(y2 - y1, x2 - x1)
    d.polygon([(x2, y2), (x2 - head * math.cos(a - .45), y2 - head * math.sin(a - .45)), (x2 - head * math.cos(a + .45), y2 - head * math.sin(a + .45))], fill=col)
def header(im, title, sub, tag, tagcol):
    d = ImageDraw.Draw(im); w = im.width
    d.rectangle((0, 0, w, 170), fill=PUR)
    for y in range(25, 170, 50):
        for x in range(25, w, 50): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=DOT)
    d.line((0, 170, w, 170), fill=INK, width=8)
    t = sticker(title, 64, WHITE); im.alpha_composite(t, (60, 24)); T(d, (64, 26 + t.height + 2), sub, font=font(30), fill=YEL)
    tg = panel(int(tl(d, tag, 34)) + 56, 64, fill=tagcol, r=32, shadow=7); ImageDraw.Draw(tg).text((28, 12), tag, font=font(34), fill=WHITE)
    im.alpha_composite(tg, (w - tg.width - 60, 52))
def footer(im, txt='duck-minigame-kit · 小金鱼箱子'):
    d = ImageDraw.Draw(im); T(d, (im.width - 60 - tl(d, txt, 24), im.height - 46), txt, font=font(24), fill=GREY)
def save(im, name): im.convert('RGB').save(os.path.join(OUT, name + '.png'), optimize=True); print('  ', name + '.png')

S = WF['steps']

# ---------- 总览 ----------
im = canvas(); header(im, '叠叠鸭小游戏 · 快速搭建流程', WF['principle'], '总览', DEEP); d = ImageDraw.Draw(im)
pos = []; bw, bh = 330, 200
row1 = S[:5]; row2 = S[5:]
for i, s in enumerate(row1): pos.append((70 + i * 365, 250))
for i, s in enumerate(row2): pos.append((70 + (4 - i) * 365, 640))
for k, (s, (x, y)) in enumerate(zip(S, pos)):
    col = PH[s['phase']]; im.alpha_composite(panel(bw, bh, fill=WHITE), (x, y))
    d.rounded_rectangle((x, y, x + bw - 1, y + 62), radius=30, fill=col, outline=INK, width=5); d.rectangle((x + 5, y + 34, x + bw - 6, y + 62), fill=col); d.line((x, y + 62, x + bw - 1, y + 62), fill=INK, width=5)
    T(d, (x + bw / 2, y + 32), f"{s['id']}  {s['name']}", font=font(36), fill=WHITE, anchor='mm')
    T(d, (x + bw / 2, y + 95), s['time'], font=font(28), fill=col, anchor='mm')
    for j, l in enumerate(wrap(d, s['goal'], 24, bw - 40)[:3]): T(d, (x + bw / 2, y + 132 + j * 30), l, font=font(24), fill=INK, anchor='mm')
    bx = x + bw - 16
    for bb in reversed(s.get('brain', [])):
        bw2 = int(tl(d, bb['id'], 24)) + 26; bx -= bw2
        im.alpha_composite(panel(bw2, 38, fill=DEEP, r=19, border=3, shadow=4), (bx, y - 22)); d = ImageDraw.Draw(im); T(d, (bx + 13, y - 18), bb['id'], font=font(24), fill=YEL); bx -= 8
for k in range(len(S) - 1):
    (x1, y1), (x2, y2) = pos[k], pos[k + 1]
    if y1 == y2:
        if x2 > x1: arrow(d, x1 + bw + 4, y1 + bh / 2, x2 - 8, y2 + bh / 2)
        else: arrow(d, x1 - 4, y1 + bh / 2, x2 + bw + 8, y2 + bh / 2)
    else: arrow(d, x1 + bw / 2, y1 + bh + 6, x2 + bw / 2, y2 - 10)
# 回灌环：从 8 回到 0
x8, y8 = pos[8]; x0, y0 = pos[0]
d.line((x8, y8 + bh / 2, 30, y8 + bh / 2), fill=DEEP, width=8); d.line((30, y8 + bh / 2, 30, y0 + bh / 2), fill=DEEP, width=8); arrow(d, 30, y0 + bh / 2, x0 - 8, y0 + bh / 2, col=DEEP)
s1 = sticker('回灌：经验变成下一单的默认做法', 30, YEL, stroke=5, shadow=5); im.alpha_composite(s1, (60, 540))
lg = 70
im.alpha_composite(panel(64, 36, fill=DEEP, r=18, border=3, shadow=4), (1120, 973)); d = ImageDraw.Draw(im); T(d, (1140, 976), 'J', font=font(24), fill=YEL); T(d, (1200, 975), '= 交给主脑（赛博小晚 3.0）做 IP 判断', font=font(28), fill=INK)
for nm, col in PH.items():
    d.rounded_rectangle((lg, 975, lg + 34, 1009), radius=8, fill=col, outline=INK, width=3); T(d, (lg + 44, 975), nm, font=font(28), fill=INK); lg += 150
footer(im); save(im, 'overview')

# ---------- 每一步 ----------
for s in S:
    im = canvas(); col = PH[s['phase']]
    header(im, f"第 {s['id']} 步 · {s['name']}", f"{s['time']}　｜　{s['goal']}", s['phase'], col); d = ImageDraw.Draw(im)
    y = 205; h = 400
    box(im, 60, y, 380, h, fill=LIGHT, title='输入', items=s['inputs'], size=30)
    box(im, 520, y, 840, h, fill=WHITE, title='做什么', items=[f'{i + 1}. {a}' for i, a in enumerate(s['actions'])], bullet='', size=31)
    box(im, 1440, y, 420, h, fill=PALE_O, title='产出', tcol=ORA, items=s['outputs'], size=30)
    arrow(d, 452, y + h / 2, 508, y + h / 2); arrow(d, 1372, y + h / 2, 1428, y + h / 2)
    y2 = 630; h2 = 215
    box(im, 60, y2, 1100, h2, fill=PALE_Y, title='关卡：全部通过才进入下一步', tcol=(150, 110, 0), items=s['gates'], bullet='✓', size=29)
    box(im, 1200, y2, 660, h2, fill=PALE_R, title='在防哪些坑', tcol=RED, items=s['pitfalls'], bullet='!', size=29)
    yb = 870; d = ImageDraw.Draw(im)
    if s.get('brain'):
        im.alpha_composite(panel(1800, 76, fill=DEEP, r=26, shadow=7), (60, yb)); d = ImageDraw.Draw(im)
        T(d, (90, yb + 18), '交给主脑 · 赛博小晚 3.0', font=font(32), fill=YEL)
        tx = 500
        for b in s['brain']:
            t = f"{b['id']} {b['name']}：{b['ask']}"
            T(d, (tx, yb + 22), t, font=font(26), fill=WHITE); tx += int(tl(d, t, 26)) + 40
    else:
        T(d, (60, yb + 22), '这一步没有 IP 判断：执行者按标准自己做，不打扰主脑', font=font(28), fill=GREY)
    tx = 60; T(d, (tx, 975), '用到：', font=font(28), fill=GREY); tx += 90
    for t in s['tools']:
        w = int(tl(d, t, 24)) + 36
        if tx + w > 1700: break
        im.alpha_composite(panel(w, 44, fill=WHITE, r=22, border=3, shadow=4), (tx, 968)); d = ImageDraw.Draw(im); T(d, (tx + 18, 976), t, font=font(24), fill=PUR); tx += w + 16
    footer(im); save(im, f"step-{s['id']:02d}")

# ---------- 工具包地图 ----------
im = canvas(); header(im, '工具包里有什么', '模板管「每次都一样的代码」，脚本管「每次都要做的检查」，文档管「每次都要守的规矩」', '地图', DEEP); d = ImageDraw.Draw(im)
cols = [('template/ 模板', PUR, ['src_template.html  游戏起步代码（步骤 1）', '01_需求.md  一页需求（步骤 0）', '03_验收清单.md  过 / 不过（步骤 6）', '04_复盘.md  复盘模板（步骤 8）']),
        ('tools/ 脚本', ORA, ['new_game.py  建项目（0）', 'smoke_test.js  冒烟测试（1、3）', 'build_toy.py  打包（7）', 'check_toy.py  上架检查（7）', 'retro.py  复盘数据（8）', 'diagrams.py  重新出图']),
        ('docs/ 文档', BLUE, ['workflow.json  流程数据（唯一来源）', '小游戏开发流程  完整说明', '制作经验 · 手感标准', '鸭子比例 · Agent 接口规范', '质量标准 · Toy 填表标准'])]
for i, (t, c, items) in enumerate(cols):
    x = 60 + i * 620; im.alpha_composite(panel(580, 760, fill=WHITE), (x, 230))
    d.rounded_rectangle((x, 230, x + 579, 310), radius=30, fill=c, outline=INK, width=5); d.rectangle((x + 5, 280, x + 574, 310), fill=c); d.line((x, 310, x + 579, 310), fill=INK, width=5)
    T(d, (x + 290, 270), t, font=font(44), fill=WHITE, anchor='mm'); yy = 345
    for it in items:
        name, _, rest = it.partition('  ')
        T(d, (x + 34, yy), name, font=font(30), fill=c); yy += 40
        if rest: T(d, (x + 54, yy), rest, font=font(26), fill=INK); yy += 44
        yy += 14
footer(im); save(im, 'kit-map')

# ---------- 模板结构 ----------
im = canvas(); header(im, '起步模板长什么样', '绿色 = 已经写好、不用改；橙色 = 每个游戏要改（代码里搜「【改】」）', '模板', PUR); d = ImageDraw.Draw(im)
fixed = ['画布 540×960 等比缩放（手机 + 电脑）', '分辨率上限 2（手机不卡）', 'B站 App 安全区（胶囊、互动条）', '存档（带游戏前缀）', '固定种子随机（视频可复现）', '测试口子 start/brief/act/result（#dev 才开）', '按钮、触屏、空格键', '静音、中 / EN 切换', '越界检查（#dev 打印）', '背景离屏缓存']
change = ['S 文字表（中英所有文字）', 'reset()：每局初始数据', 'playerAction()：唯一的操作', 'update()：每帧逻辑', 'rating()：评级规则', 'Engine.brief()：给测试的信息', 'playScreen()：游戏画面']
box(im, 60, 220, 880, 780, fill=(225, 245, 232), title='✓ 固定部分', tcol=GRN, items=fixed, bullet='✓', size=30, tsize=42)
box(im, 980, 220, 880, 780, fill=PALE_O, title='【改】 每个游戏不同', tcol=ORA, items=change, bullet='→', size=30, tsize=42)
footer(im); save(im, 'template-map')

# ---------- 复盘回灌环 ----------
im = canvas(); header(im, '复盘与回灌：越做越快', '专业叫法：项目复盘（Retrospective）+ 经验回灌，整体是持续改进闭环（PDCA）', '进化', DEEP); d = ImageDraw.Draw(im)
cx, cy, R = 960, 545, 290
nodes = [('计划 Plan', '填需求 · 选方向', PUR), ('执行 Do', '步骤 1–7 做游戏', ORA), ('检查 Check', 'retro.py 出数据\n补全做对的 · 踩的坑', BLUE), ('改进 Act', '回灌清单 → 你批准\n改模板 / 脚本 / 文档\n记 CHANGELOG', GRN)]
pts = []
for i, (t, sub, c) in enumerate(nodes):
    a = -math.pi / 2 + i * math.pi / 2; x, y = cx + R * 1.6 * math.cos(a), cy + R * 0.95 * math.sin(a); pts.append((x, y))
for i in range(4):
    a1 = -math.pi / 2 + i * math.pi / 2 + .5; a2 = -math.pi / 2 + (i + 1) * math.pi / 2 - .5
    p1 = (cx + R * 1.25 * math.cos(a1), cy + R * 0.8 * math.sin(a1)); p2 = (cx + R * 1.25 * math.cos(a2), cy + R * 0.8 * math.sin(a2))
    arrow(d, *p1, *p2, col=DEEP, w=9, head=26)
for (t, sub, c), (x, y) in zip(nodes, pts):
    w, h = 400, 196; im.alpha_composite(panel(w, h, fill=WHITE), (int(x - w / 2), int(y - h / 2))); d = ImageDraw.Draw(im)
    T(d, (x, y - h / 2 + 40), t, font=font(40), fill=c, anchor='mm')
    for j, l in enumerate(sub.split('\n')): T(d, (x, y - h / 2 + 88 + j * 33), l, font=font(26), fill=INK, anchor='mm')
c = sticker('下一单', 54, YEL); im.alpha_composite(c, (cx - c.width // 2, cy - 60)); T(d, (cx, cy + 30), '默认就带上这一单的经验', font=font(28), fill=INK, anchor='mm')
box(im, 60, 935, 1800, 90, fill=PALE_Y, title=None, items=['判断标准：下一个游戏大概率还会遇到 → 回灌进模板 / 脚本 / 文档；只属于这个游戏 → 留在本单复盘'], bullet='', size=32)
footer(im); save(im, 'loop')

# ---------- 主脑与执行 ----------
im = canvas(); header(im, '主脑 + 执行：围绕主脑搭建', '脑管「该不该、对不对」（IP 判断），手管「怎么做」（代码、出图、检查）', '架构', DEEP); d = ImageDraw.Draw(im)
im.alpha_composite(panel(1100, 200, fill=DEEP, r=34), (410, 205)); d = ImageDraw.Draw(im)
st_ = sticker('主脑 · 赛博小晚 3.0', 54, YEL); im.alpha_composite(st_, (960 - st_.width // 2, 225)); d = ImageDraw.Draw(im)
T(d, (960, 330), '依据 IP 档案做判断：结论 + 决定性理由 + 唯一会改变结论的未知', font=font(28), fill=WHITE, anchor='mm')
T(d, (960, 372), '小金鱼箱子拍板', font=font(28), fill=YEL, anchor='mm')
js = [(b['id'], b['name'], st['id']) for st in S for b in st.get('brain', [])]
gw = 238; gx = (1920 - (len(js) * gw + (len(js) - 1) * 12)) // 2
for i, (jid, nm, sid) in enumerate(js):
    x = gx + i * (gw + 12); d.line((x + gw / 2, 410, x + gw / 2, 470), fill=DEEP, width=5)
    im.alpha_composite(panel(gw, 120, fill=WHITE, r=22), (x, 470)); d = ImageDraw.Draw(im)
    T(d, (x + gw / 2, 505), jid, font=font(36), fill=DEEP, anchor='mm'); T(d, (x + gw / 2, 552), nm, font=font(28), fill=INK, anchor='mm')
    T(d, (x + gw / 2, 625), f'第 {sid} 步', font=font(24), fill=GREY, anchor='mm')
im.alpha_composite(panel(1800, 250, fill=LIGHT, r=30), (60, 680)); d = ImageDraw.Draw(im)
T(d, (100, 705), '执行 · Claude + duck-minigame 工具包', font=font(40), fill=PUR)
T(d, (100, 772), '0 立项 → 1 v0.1 → 2 美术 → 3 测试口子 → 4 手感 → 5 界面双语 → 6 打分 → 7 上架 → 8 复盘', font=font(31), fill=INK)
T(d, (100, 832), '不是 IP 的事（数值、代码、打包、填表）执行者自己按标准做，不打扰主脑', font=font(28), fill=GREY)
T(d, (100, 876), '每次判断记进 05_IP判断记录.md；没装小晚先提醒安装，装不了才按方法摘要自判并注明', font=font(28), fill=GREY)
footer(im); save(im, 'brain')

# ---------- 人看图，Agent 读数据 ----------
im = canvas(); header(im, '人看得懂，Agent 也看得懂', '同一份数据，两种读法：改一处，两边一起更新', '说明', DEEP); d = ImageDraw.Draw(im)
im.alpha_composite(panel(520, 220, fill=YEL), (700, 240)); T(d, (960, 310), 'docs/workflow.json', font=font(44), fill=INK, anchor='mm'); T(d, (960, 375), '流程的唯一来源', font=font(30), fill=INK, anchor='mm')
box(im, 120, 600, 760, 380, fill=WHITE, title='给人看', tcol=PUR, items=['README.md：一页讲清楚', 'docs/images/：总览、每一步、地图、模板、复盘环', 'tools/diagrams.py 从 JSON 自动出图'], size=32, tsize=44)
box(im, 1040, 600, 760, 380, fill=WHITE, title='给 Agent 看', tcol=ORA, items=['AGENTS.md：入口、规则、命令、关卡', 'workflow.json：每一步的输入 / 动作 / 产出 / 关卡', '脚本：结果写「通过 / 不通过」，并返回退出码'], size=32, tsize=44)
arrow(d, 860, 470, 500, 590, w=10, head=28); arrow(d, 1060, 470, 1420, 590, w=10, head=28)
footer(im); save(im, 'human-and-agent')
print('done')

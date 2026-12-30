#!/usr/bin/env python3
"""上传 Toy 前的自动检查。用法：python3 check_toy.py <打包文件夹> [包.zip]
全部通过退出码 0；有 ❌ 退出码 1。⚠️ 是提醒，不挡发布。"""
import os, re, sys, zipfile, struct
d = sys.argv[1]; z = sys.argv[2] if len(sys.argv) > 2 else None
bad = 0
def ok(m): print('✅', m)
def no(m):
    global bad; bad += 1; print('❌', m)
def warn(m): print('⚠️ ', m)
def img_size(p):
    b = open(p, 'rb').read(64 * 1024)
    if b[:8] == b'\x89PNG\r\n\x1a\n': return struct.unpack('>II', b[16:24])
    if b[:2] == b'\xff\xd8':
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF: i += 1; continue
            m = b[i + 1]
            if m in (0xC0, 0xC1, 0xC2): h, w = struct.unpack('>HH', b[i + 5:i + 9]); return (w, h)
            i += 2 + struct.unpack('>H', b[i + 2:i + 4])[0]
    return None
idx = os.path.join(d, 'index.html')
if not os.path.exists(idx): no('没有 index.html'); sys.exit(1)
html = open(idx, encoding='utf-8').read(); kb = len(html.encode()) / 1024
(ok if kb <= 1024 else no)(f'index.html {kb:.0f} KB（上限 1024 KB）')
for ph in ('__FONTCSS__', '__ASSETS__', '__TITLE_ZH__', '__TITLE_EN__', '__GAME_ID__'):
    if ph in html: no(f'占位符没替换：{ph}')
t = re.search(r'<title>(.*?)</title>', html, re.S)
(ok if t and t.group(1).strip() else no)(f'<title>：{t.group(1).strip() if t else "缺失"}（Toy 名称会读它）')
for p in re.findall(r"""['"(](\./(?:img|fonts)/[^'")\s]+)""", html):
    if not os.path.exists(os.path.join(d, p[2:])): no(f'引用的文件不存在：{p}')
if re.search(r'/home/|/Users/|file://|localhost|127\.0\.0\.1', html): no('代码里有本地路径或 localhost')
else: ok('没有本地路径')
(ok if 'Math.min(2' in html else warn)('DPR 上限 2' if 'Math.min(2' in html else '没找到 DPR 上限 2（手机可能卡）')
(ok if 'getContainerState' in html else warn)('已接 safeArea' if 'getContainerState' in html else '没接 safeArea（App 内会被胶囊和互动条盖住）')
if re.search(r'window\.(game|Engine)\s*=', html) and not re.search(r'if\s*\(\s*DEV\s*\)\s*window\.', html):
    no('测试口子直接挂在 window 上（发布版只能在 #dev 时挂）')
else: ok('测试口子没有对外暴露')
if re.search(r'(token|secret|api[_-]?key|Bearer)\s*[:=]', html, re.I): no('代码里疑似有密钥 / token')
cov = os.path.join(d, 'cover_4x3.jpg')
if os.path.exists(cov):
    s = img_size(cov); kbc = os.path.getsize(cov) / 1024
    (ok if s and abs(s[0] / s[1] - 4 / 3) < 0.02 else no)(f'封面 {s} 比例 4:3')
    (ok if kbc < 500 else warn)(f'封面 {kbc:.0f} KB')
else: warn('没有 cover_4x3.jpg（上传时也可以单独选）')
ico = os.path.join(d, 'icon_500.png')
if os.path.exists(ico):
    s = img_size(ico); (ok if s and s[0] == s[1] else no)(f'图标 {s} 1:1')
else: warn('没有 icon_500.png')
if z:
    zs = os.path.getsize(z) / 1024 / 1024; (ok if zs <= 50 else no)(f'zip {zs:.2f} MB（上限 50 MB）')
    with zipfile.ZipFile(z) as zz: (ok if 'index.html' in zz.namelist() else no)('zip 根目录有 index.html')
print('—— 结果：', '通过' if not bad else f'{bad} 项不通过')
sys.exit(1 if bad else 0)

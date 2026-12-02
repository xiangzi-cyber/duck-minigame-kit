#!/usr/bin/env python3
"""Toy 拆分打包：index.html 只放代码；图片放 img/，字体放 fonts/（Toy 要求 index.html 解压后 ≤1MB）。
用法：python3 build_toy.py <src.html> <输出文件夹> [--assets assets.json] [--img-dir 图片文件夹]
          [--zcool 字体.ttf] [--fredoka 字体.woff] [--cover cover.jpg] [--icon icon.png] [--zip 包名.zip]
- 图片两种来源：assets.json（{key: dataURL}）或 --img-dir（文件名去扩展名 = key）
- 中文字体按源码里用到的字自动裁剪（需要 pyftsubset；没有就整包复制并提示）
- 打完自动跑 check_toy.py
"""
import argparse, json, base64, os, shutil, subprocess, sys, tempfile, zipfile
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--assets'); ap.add_argument('--img-dir'); ap.add_argument('--zcool'); ap.add_argument('--fredoka')
ap.add_argument('--cover'); ap.add_argument('--icon'); ap.add_argument('--zip')
a = ap.parse_args()
src = open(a.src, encoding='utf-8').read()
shutil.rmtree(a.out, ignore_errors=True); os.makedirs(a.out + '/img'); os.makedirs(a.out + '/fonts')
P = {}
if a.assets and os.path.exists(a.assets):
    for k, v in json.load(open(a.assets)).items():
        head, b = v.split(',', 1); ext = 'webp' if 'webp' in head else ('png' if 'png' in head else 'jpg')
        open(f'{a.out}/img/{k}.{ext}', 'wb').write(base64.b64decode(b)); P[k] = f'./img/{k}.{ext}'
if a.img_dir:
    for f in sorted(os.listdir(a.img_dir)):
        k, ext = os.path.splitext(f)
        if ext.lower() in ('.webp', '.png', '.jpg', '.jpeg'):
            shutil.copy(os.path.join(a.img_dir, f), f'{a.out}/img/{f}'); P[k] = f'./img/{f}'
css = []
if a.fredoka:
    shutil.copy(a.fredoka, a.out + '/fonts/fredoka.woff'); css.append("@font-face{font-family:'Fredoka';src:url(./fonts/fredoka.woff) format('woff');font-display:block}")
if a.zcool:
    chars = set(c for c in src if ord(c) > 32) | set('0123456789%+×♥？！：·「」，。…')
    tmp = tempfile.mkdtemp(); cf = os.path.join(tmp, 'chars.txt'); open(cf, 'w', encoding='utf-8').write(''.join(sorted(chars)))
    try:
        subprocess.run(['pyftsubset', a.zcool, f'--text-file={cf}', '--flavor=woff', f'--output-file={a.out}/fonts/zk.woff'], check=True)
        zk = 'zk.woff'; fmt = 'woff'
    except Exception as e:
        print('⚠️ 没有 pyftsubset（pip install fonttools brotli），整包复制字体，体积会变大：', e)
        zk = os.path.basename(a.zcool); shutil.copy(a.zcool, f'{a.out}/fonts/{zk}'); fmt = 'truetype'
    css.append(f"@font-face{{font-family:'ZCOOL KuaiLe';src:url(./fonts/{zk}) format('{fmt}');font-display:block}}")
out = src.replace('__FONTCSS__', '\n'.join(css)).replace('__ASSETS__', json.dumps(P, ensure_ascii=False))
open(a.out + '/index.html', 'w', encoding='utf-8').write(out)
if a.cover: shutil.copy(a.cover, a.out + '/cover_4x3.jpg')
if a.icon: shutil.copy(a.icon, a.out + '/icon_500.png')
print(f'index.html {len(out.encode())//1024} KB · 图片 {len(P)} 张')
if a.zip:
    with zipfile.ZipFile(a.zip, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(a.out):
            for f in files: p = os.path.join(root, f); z.write(p, os.path.relpath(p, a.out))
    print('zip', a.zip, os.path.getsize(a.zip)//1024, 'KB')
here = os.path.dirname(os.path.abspath(__file__))
sys.exit(subprocess.call([sys.executable, os.path.join(here, 'check_toy.py'), a.out] + ([a.zip] if a.zip else [])))

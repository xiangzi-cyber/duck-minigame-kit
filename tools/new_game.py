#!/usr/bin/env python3
"""新建一个叠叠鸭小游戏项目（第 N 单）。
用法：python3 new_game.py <项目文件夹> --zh 中文名 --en "English Name" --id 存档前缀
例：python3 new_game.py "../../03_合作与衍生游戏/李九奥老师_X商单/第2单_霓虹寻鸭" --zh 霓虹寻鸭 --en "Neon Duck Hunt" --id ddy_neon
"""
import argparse, os, shutil, datetime, json
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--zh', required=True); ap.add_argument('--en', required=True); ap.add_argument('--id', required=True)
a = ap.parse_args()
if os.path.exists(a.folder) and os.listdir(a.folder): raise SystemExit(f'文件夹已存在且不为空：{a.folder}')
today = datetime.date.today().isoformat()
for d in ['游戏/img_src', '游戏/备份', '视频', '交付包', '截图']: os.makedirs(os.path.join(a.folder, d), exist_ok=True)
src = open(os.path.join(KIT, 'template/src_template.html'), encoding='utf-8').read()
src = src.replace('__TITLE_ZH__', a.zh).replace('__TITLE_EN__', a.en).replace('__GAME_ID__', a.id)
open(os.path.join(a.folder, '游戏/src.html'), 'w', encoding='utf-8').write(src)
json.dump({}, open(os.path.join(a.folder, '游戏/assets.json'), 'w'))
req = open(os.path.join(KIT, 'template/01_需求.md'), encoding='utf-8').read().replace('《游戏名》', f'《{a.zh}》').replace('YYYY-MM-DD', today)
open(os.path.join(a.folder, '01_需求.md'), 'w', encoding='utf-8').write(req)
open(os.path.join(a.folder, '02_更新日志.md'), 'w', encoding='utf-8').write(f'# 《{a.zh}》更新日志\n\n> 最新在上。每版写：改了什么、为什么、数值。改之前先备份到 游戏/备份/。\n\n## {today} v0.0 建项目\n- 用 duck-minigame-kit 模板生成\n')
shutil.copy(os.path.join(KIT, 'template/03_验收清单.md'), os.path.join(a.folder, '03_验收清单.md'))
shutil.copy(os.path.join(KIT, 'template/05_IP判断记录.md'), os.path.join(a.folder, '05_IP判断记录.md'))
print('已建好：', a.folder)
print('第一件事：J0 做不做，交给主脑赛博小晚 3.0（docs/主脑_赛博小晚.md），结论记进 05_IP判断记录.md')
print('然后：填 01_需求.md → 在 游戏/src.html 里搜「【改】」写核心循环 → python3 build_toy.py 打包')

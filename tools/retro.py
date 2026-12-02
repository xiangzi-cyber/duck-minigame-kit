#!/usr/bin/env python3
"""每单结束后的复盘：自动收集数据，生成 04_复盘.md，列出「回灌清单」的候选项。
用法：python3 retro.py <项目文件夹> [--toy 打包文件夹] [--zip 包.zip]
它只生成草稿；分析由 Claude 补全，回灌清单由用户批准后才改通用文件。"""
import argparse, os, re, subprocess, sys, datetime, glob
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument('folder'); ap.add_argument('--toy'); ap.add_argument('--zip'); a = ap.parse_args()
F = a.folder; out = []
def rd(p):
    try: return open(p, encoding='utf-8').read()
    except Exception: return ''
log = rd(os.path.join(F, '02_更新日志.md'))
vers = re.findall(r'^##\s+(\d{4}-\d{2}-\d{2})?\s*(v[\d.]+[a-z]?)', log, re.M)
dates = sorted({d for d, _ in vers if d})
out.append(f'- 版本数：{len(vers)}（{", ".join(v for _, v in vers[::-1][:20])}{" …" if len(vers) > 20 else ""}）')
if dates: out.append(f'- 时间：{dates[0]} → {dates[-1]}（{(datetime.date.fromisoformat(dates[-1]) - datetime.date.fromisoformat(dates[0])).days + 1} 天）')
small = [v for _, v in vers if re.match(r'v0\.9[a-z]', v)]
out.append(f'- v0.9 之后的小修：{len(small)} 个' + ('（⚠️ 超过 3 个：小问题没攒成一批）' if len(small) > 3 else ''))
fix = len(re.findall(r'修|bug|回退|返工|重做|漏', log))
out.append(f'- 更新日志里「修 / 返工 / 漏」类字样：{fix} 处')
bk = glob.glob(os.path.join(F, '游戏/备份/*.html')); out.append(f'- 备份数：{len(bk)}' + ('' if len(vers) < 3 or len(bk) >= len(vers) // 2 else '（⚠️ 备份少于版本数一半：改之前没备份）'))
src = os.path.join(F, '游戏/src.html')
if os.path.exists(src):
    r = subprocess.run(['node', os.path.join(KIT, 'tools/smoke_test.js'), src], capture_output=True, text=True)
    out.append('- 冒烟测试：' + ('✅ 通过' if r.returncode == 0 else '❌ ' + (r.stderr or r.stdout).strip().splitlines()[-1][:120]))
    s = rd(src); left = len(re.findall('【改】', s)); out.append(f'- 源码里还剩「【改】」标记：{left} 处' + ('（模板占位没清理干净）' if left else ''))
toy = a.toy or (os.path.join(F, '交付包/toy') if os.path.isdir(os.path.join(F, '交付包/toy')) else None)
if toy:
    r = subprocess.run([sys.executable, os.path.join(KIT, 'tools/check_toy.py'), toy] + ([a.zip] if a.zip else []), capture_output=True, text=True)
    bad = [l for l in r.stdout.splitlines() if l.startswith('❌') or l.startswith('⚠️')]
    out.append('- 上架检查：' + ('✅ 全部通过' if not bad else '；'.join(bad)))
ipj = rd(os.path.join(F, '05_IP判断记录.md'))
if ipj:
    rows = [l for l in ipj.splitlines() if re.match(r'\|\s*\S', l) and re.search(r'J\d', l) and not l.startswith('| 时间')]
    done = [l for l in rows if re.search(r'J\d[^|]*\|[^|]*\S[^|]*\|\s*\S', l) and l.count('|') > 4 and l.split('|')[4].strip()]
    ids = sorted(set(re.findall(r'J\d', ' '.join(done))))
    miss = [j for j in ['J0','J1','J2','J3','J4','J5','J6'] if j not in ids and j != 'J6']
    nox = sum(1 for l in done if '未调用小晚' in l)
    out.append(f'- IP 判断：已做 {", ".join(ids) or "无"}' + (f'；⚠️ 缺 {", ".join(miss)}' if miss else '') + (f'；⚠️ {nox} 次未调用小晚' if nox else ''))
else: out.append('- IP 判断：⚠️ 没有 05_IP判断记录.md')
chk = rd(os.path.join(F, '03_验收清单.md'))
if chk:
    done, todo = chk.count('- [x]'), chk.count('- [ ]'); out.append(f'- 验收清单：{done} 项已勾，{todo} 项未勾')
# 回灌候选：日志里出现、但通用文件里还没有的关键词
general = ''.join(rd(p) for p in [os.path.join(KIT, 'docs', n) for n in ['B站Toy小游戏_制作经验.md', '小游戏开发流程_从需求到上线.md', '商单质量标准.md']])
cands = []
for line in log.splitlines():
    if line.lstrip().startswith('#'): continue
    if re.search(r'修|坑|改成|规范|标准|以后|下次', line) and len(line) > 12:
        key = re.sub(r'[\s#*`\-]+', '', line)[:16]
        if key and key not in general: cands.append(line.strip().lstrip('-').strip()[:120])
out.append('\n**回灌候选（来自更新日志，需人工判断）**')
out += [f'- {c}' for c in cands[:15]] or ['- （没找到）']
tpl = rd(os.path.join(KIT, 'template/04_复盘.md'))
name = re.search(r'《(.+?)》', log); title = name.group(1) if name else os.path.basename(os.path.abspath(F))
res = tpl.replace('《游戏名》', f'《{title}》').replace('YYYY-MM-DD', datetime.date.today().isoformat()).replace('__AUTO__', '\n'.join(out))
dst = os.path.join(F, '04_复盘.md')
if os.path.exists(dst): dst = os.path.join(F, f'04_复盘_{datetime.datetime.now():%H%M}.md')
open(dst, 'w', encoding='utf-8').write(res)
print(res.split('## 二')[0]); print('已生成：', dst)

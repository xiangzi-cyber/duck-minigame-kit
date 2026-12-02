# duck-minigame-kit · 叠叠鸭小游戏快速搭建工具包

> 流程见 `../小游戏开发流程_从需求到上线.md`；Skill：`duck-minigame`。
> 叠叠鸭科夫、好感度 100 都是同一个逻辑：**先定约束和核心循环 → 当晚出能玩的 v0.1 → 一版改一件事 → 打分 → 上架适配**。这个包把每次都一样的部分做成了模板和脚本。

## 里面有什么
| 文件 | 用途 |
|---|---|
| template/src_template.html | 游戏起步模板。已经写好：540×960 画布适配、DPR≤2、B 站安全区、存档、中英双语、固定种子随机、Agent 测试口子（#dev 才开）、按钮与输入、静音、语言切换、越界检查、离屏背景缓存、首页/结算页。要改的地方搜「【改】」 |
| template/01_需求.md | 一页需求模板 |
| template/03_验收清单.md | 交付前过 / 不过清单 |
| tools/new_game.py | 新建项目文件夹（需求、更新日志、验收清单、游戏/src.html） |
| tools/build_toy.py | Toy 拆分打包 + 打 zip + 自动检查 |
| tools/check_toy.py | 上传前检查：index.html ≤1MB、zip ≤50MB、占位符、标题、引用文件、本地路径、DPR、safeArea、测试口子、密钥、封面 4:3、图标 1:1 |
| fonts/ | ZCOOL 快乐体（中文）、Fredoka（英文数字） |
| tools/retro.py | **每单结束后的复盘**：自动收集版本数、天数、小修数、备份、冒烟测试、上架检查、验收清单，生成 `04_复盘.md` 和「回灌清单」候选 |
| template/04_复盘.md | 复盘模板（数据 / 做对的 / 坑 / 回灌清单 / 和上一单比） |
| CHANGELOG.md | 工具包自己的更新记录：每次回灌写一条 |
| tools/smoke_test.js | 不开浏览器的冒烟测试：能启动、测试口子能打完一局 |

## 四条命令
```bash
cd ~/Desktop/叠叠鸭鸭科夫/04_工作流/duck-minigame-kit/tools

# 1 新建
python3 new_game.py "../../../03_合作与衍生游戏/李九奥老师_X商单/第2单_霓虹寻鸭" --zh 霓虹寻鸭 --en "Neon Duck Hunt" --id ddy_neon

# 2 测试（改完代码随时跑）
node smoke_test.js ".../第2单_霓虹寻鸭/游戏/src.html"

# 3 打包 + 检查
python3 build_toy.py 游戏/src.html 交付包/toy --img-dir 游戏/img_src \
  --zcool ../fonts/ZCOOLKuaiLe-Regular.ttf --fredoka ../fonts/fredoka-latin-600-normal.woff \
  --cover 交付包/cover_4x3.jpg --icon 交付包/icon_500.png --zip 交付包/<游戏名>_Toy包.zip
```
# 4 复盘（每单结束后）
python3 retro.py ".../第2单_霓虹寻鸭"
```

需要：python3（打包裁字体要 `pip install fonttools brotli`）、node。

## 约定
- 图片：webp，放 `游戏/img_src/`，文件名 = 代码里的 key（`IMG.key`）
- 改代码前先把 `src.html` 复制到 `游戏/备份/src_v0.X.html`，再写 `02_更新日志.md`
- 字体在 `fonts/`：ZCOOL 快乐体、Fredoka 600（开源字体）

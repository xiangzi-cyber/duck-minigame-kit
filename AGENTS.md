# AGENTS.md · 给 Agent 的说明

> 你是接手「叠叠鸭小游戏」开发的 Agent。先读完本文件再动手。人类说明见 README.md。

## ⭐ 最重要：围绕主脑搭建
- **主脑 = 赛博小晚 3.0**（cyber-xiaowan Skill；安装包在项目文件夹 `04_工作流/pv-skills-zip/cyber-xiaowan-3.0.0.zip`）。**只在两头出场**：立项判断做不做（J0）、你自评到 80 分后让她查漏（J4）、每单复盘（J6）。**80 分之前不问她**，执行细节你和用户直接定。
- 三个判断点：J0 做不做、J4 80 分查漏、J6 IP 复盘。协议、请求卡、方法摘要见 `docs/主脑_赛博小晚.md`；判断标准是 `docs/IP档案.md`。
- 立项和查漏的结论由用户拍板；中间执行不打扰主脑。
- 没装小晚：先提醒用户安装；用户确认装不了，才按方法摘要自判，并在 `05_IP判断记录.md` 写「未调用小晚」。
- 主脑给建议，**小金鱼箱子拍板**。每次判断都记进项目的 `05_IP判断记录.md`。

## 1. 这是什么
叠叠鸭 IP（作者：小金鱼箱子）的小游戏快速搭建工具包。目标：3 天内从一页需求做到 B 站 Toy 上架。

## 2. 唯一事实来源
- 流程：`docs/workflow.json`（9 步，每步有 inputs / actions / outputs / tools / gates / pitfalls）。**按它执行；不要凭记忆**。
- 详细说明：`docs/小游戏开发流程_从需求到上线.md`
- 版本：`VERSION`；变更：`CHANGELOG.md`

## 3. 执行规则
1. 按 `workflow.json` 的 `steps` 顺序推进；每步结束时逐条核对 `gates`，全部满足才进入下一步。没满足就告诉用户哪条没过、怎么补。
2. 走到 `workflow.json` 里带 `brain` 的步骤时，先用请求卡把对应判断点交给主脑，拿到结论、用户拍板后再继续。第 0 步第一件事是 J0「做不做」判断（`docs/立项判断_做不做.md`）：符合游戏气质？对叠叠鸭 IP 特质有加成？两条都过才继续，有一条不过就停下告诉用户。**判断的主脑用赛博小晚 3.0**（cyber-xiaowan Skill）：环境里有就调用她，没有就按该文件「小晚方法摘要」执行；结论格式：做 / 不做 / 换方向 + 决定性理由 + 唯一会改变结论的未知。之后进入 0B 定方向：按 `docs/定方向_方案卡.md` 出三个方案卡（`tools/proposal_cards.py`），推荐的做精美、备选的简版，让用户看卡拍板方向；用户没拍板，不写游戏代码。
3. 第 1 步只做核心循环（开始 → 玩 → 输 / 赢 → 结算 → 再来），不打磨。
4. 一个版本只改一个主题。改之前把 `游戏/src.html` 复制到 `游戏/备份/src_v0.X.html`，并在 `02_更新日志.md` 写：改了什么、为什么、数值。
5. 用户只描述感受；你负责查参考（同类游戏 2–3 款、开源项目 1 个），把感受翻译成数字，写进对应手感标准。
6. 第 8 步必须做：跑 `retro.py`，补全复盘，列回灌清单；**用户批准后**才改模板 / 脚本 / 文档，并在 `CHANGELOG.md` 记一条、升 `VERSION`。
7. 改了 `docs/workflow.json` → 跑 `python3 tools/diagrams.py` 重新出图，README 表格同步。

## 4. 命令（在 tools/ 下运行）
| 用途 | 命令 | 成功判断 |
|---|---|---|
| 新建项目 | `python3 new_game.py <dir> --zh <中文名> --en <英文名> --id <存档前缀>` | 打印「已建好」 |
| 冒烟测试 | `node smoke_test.js <src.html>` | 退出码 0，打印「冒烟测试通过」 |
| 打包 + 检查 | `python3 build_toy.py <src.html> <outdir> [--img-dir] [--zcool] [--fredoka] [--cover] [--icon] [--zip]` | 退出码 0；检查行无「❌」 |
| 只检查 | `python3 check_toy.py <outdir> [zip]` | 同上 |
| 复盘 | `python3 retro.py <dir>` | 生成 `<dir>/04_复盘.md` |
| 出图 | `python3 diagrams.py` | 生成 `docs/images/*.png` |

## 5. 项目文件夹结构（new_game.py 生成）
```
<项目>/
├─ 01_需求.md        第 0 步填
├─ 02_更新日志.md    每版一条（最新在上，标题格式「## YYYY-MM-DD v0.X 主题」，retro.py 依赖这个格式）
├─ 03_验收清单.md    第 6 步勾
├─ 04_复盘.md        第 8 步 retro.py 生成
├─ 05_IP判断记录.md  主脑每次判断记一条（J0–J6）
├─ 游戏/src.html     源码（由模板生成）
├─ 游戏/img_src/     图片 webp，文件名 = 代码里 IMG 的 key
├─ 游戏/备份/
├─ 视频/  交付包/  截图/
```

## 6. 模板约定（template/src_template.html）
- 占位符：`__TITLE_ZH__` `__TITLE_EN__` `__GAME_ID__`（new_game.py 替换）；`__FONTCSS__` `__ASSETS__`（build_toy.py 替换）。打包后不得残留。
- 要改的位置都标了「【改】」：S 文字表、reset、playerAction、update、rating、Engine.brief、playScreen。
- 不要改的固定部分：fit / DPR≤2 / initSafeArea / store / mulberry 种子随机 / 按钮与输入 / 静音 / 语言切换 / boundsCheck / bgCache。
- 测试口子 `Engine = { start(seed), brief(), act(cmd), result() }` 只在地址含 `#dev` 时挂到 `window.game`。人点屏幕必须走 `Engine.act(...)`，保证人和 Agent 走同一条路。
- 所有文字放 `S.zh` / `S.en`，绘制时用 `T(key)`；不要在绘制代码里写死中文。
- 色值只用品牌常量（PUR #8238C8、INK #2D1B4E、YEL #FFD23F、ORA #FF8500、CREAM #FFF7E6），来源 `00_品牌资产/design-dna.json`。

## 7. 上架硬性要求（check_toy.py 会查）
index.html ≤1MB（解压后）；zip ≤50MB；`<title>` 为正式名；引用的 img / fonts 文件都存在；无本地路径或 localhost；DPR 上限 2；已接 safeArea；测试口子不对外；无密钥；封面 4:3、图标 1:1。

## 8. 红线（任何时候都不能做）
- 不在代码、截图、文档、对话里写 token、密码、密钥
- 不改 `duckduck/`（叠叠鸭科夫线上代码）；商单作品和用户自己的参赛作品永远是两个产品
- 只展示游戏里真有的功能；AI 生成的卡面、立绘、短剧要标注
- 不出现 GTA、真人、真实公司名
- 博主账号的操作只能博主本人做；上传、发布、提交前先和用户确认

## 9. 与其他资料的关系
- 宣传视频：pv-workflow 仓库（商单视频结构见其 `08-AI短剧加实机-商单视频结构.md`）
- 商单发布、回填、结算：项目文件夹 `04_工作流/B站Toy商单_复盘与下单SOP.md`（含合作方信息，不在本仓库）
- 总入口：项目文件夹根目录 `00_从这里开始_交接入口.md`

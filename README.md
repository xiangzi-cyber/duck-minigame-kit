[简体中文](README.md) · [English](README.en.md)

# 叠叠鸭小游戏工作台 · duck-minigame-kit

**一个人 + 一群 AI，3 天做出一个能上架 B 站 Toy 的小游戏。**

11 月 24 日晚上立项，当晚就有能玩的原型；一个下午迭代到 v0.9，12 月 1 日上架。每次都一样的代码做成了模板，每次都要做的检查做成了脚本，踩过的坑写成了关卡。下一个游戏，从一半的完成度开始。

**[在线玩《叠叠鸭科夫》](https://apiaoqzh.site/duckov/)** · [发给你的智能体](#发给你的智能体) · [宣传 PV 工作台](https://github.com/xiangzi-cyber/ip-game-pv-workflow)

**▶ 工作台介绍：[叠叠鸭 · 游戏制作工作台](https://xiangzi.apiaoqzh.site/systems/diedieya-game/)**

![用这套工作台做的《叠叠鸭：好感度 100》实机画面](docs/media/game-demo.gif)

**案例《叠叠鸭：好感度 100》**：鸭子在半空晃，点一下放下去，叠得越稳，好感度越高。立项当晚出原型，12 月 1 日上架 B 站 Toy。上图是游戏实机画面。

## 发给你的智能体

把这段话发给你平时用的智能体（Claude、Codex、Cursor 等）：

> 请读 https://github.com/xiangzi-cyber/duck-minigame-kit 的 AGENTS.md，按里面的流程带我做一个手机小游戏。先问我想做什么、给谁玩、什么时候要上线、有没有现成的角色和美术；给我三个方向，我选定了再写代码。每做完一版先让我试玩确认。

智能体会按 [`docs/workflow.json`](./docs/workflow.json) 一步一步走，每一步结束都核对关卡，没过就告诉你哪条没过、怎么补。

当前版本：见 `VERSION` ｜ 作者：小金鱼箱子

> **人和 Agent 都能看懂**：流程只写在一个地方 —— [`docs/workflow.json`](./docs/workflow.json)。下面的图由它自动生成；Agent 请直接读 [`AGENTS.md`](./AGENTS.md)。

## 围绕主脑搭建

![主脑与执行](./docs/images/brain.png)

**主脑是赛博小晚 3.0**（[开源 Skill](https://github.com/cyberxiaowan/cyber-xiaowan)）：做不做、选哪个方向、像不像叠叠鸭、语气对不对味、IP 加成几分、对外怎么讲、这一单给 IP 留下了什么——这七个 IP 判断（J0–J6）都交给她，依据是 [IP 档案](./docs/IP档案.md)，最后由小金鱼箱子拍板。执行者（Claude + 本工具包）只管怎么做。协议见 [主脑_赛博小晚.md](./docs/主脑_赛博小晚.md)。

![人看得懂，Agent 也看得懂](./docs/images/human-and-agent.png)

---

## 整体流程

![总览](./docs/images/overview.png)

核心思路一句话：**先定约束和核心循环 → 当晚出能玩的 v0.1 → 一版只改一件事 → 打分 → 上架 → 复盘回灌**。

| 步 | 名称 | 一句话 | 图解 |
|---|---|---|---|
| 0 | 立项 | 0A 判断做不做（气质 + IP 加成）→ 0B 出三个方案卡定方向（[方案卡](./docs/定方向_方案卡.md)），再把会影响全局的决定一次定清 | [查看](./docs/images/step-00.png) |
| 1 | v0.1 可玩原型 | 只求从头玩到尾：开始、玩、输、赢、结算 | [查看](./docs/images/step-01.png) |
| 2 | 美术统一 | 截任意一帧都看得出是叠叠鸭 | [查看](./docs/images/step-02.png) |
| 3 | 测试口子 | 引擎和画面分开，测试与录视频可复现 | [查看](./docs/images/step-03.png) |
| 4 | 手感 + 动效 | 4A 把「感觉不对」翻译成数字 → 4B 动效单独打磨一轮（弹簧），质感提升一档 | [查看](./docs/images/step-04.png) |
| 5 | 界面与双语 | 中英两套流程都不出框、不重叠 | [查看](./docs/images/step-05.png) |
| 6 | 打分与验收 | 达到可以交付的线 | [查看](./docs/images/step-06.png) |
| 7 | 上架 | Toy 上传一次通过 | [查看](./docs/images/step-07.png) |
| 8 | 复盘与回灌 | 把这一单的经验变成下一单的默认做法 | [查看](./docs/images/step-08.png) |

每一步的完整说明在 [`docs/小游戏开发流程_从需求到上线.md`](./docs/小游戏开发流程_从需求到上线.md)。

---

## 为什么第一版就能有一半的完成度

**先判断做不做**：符合游戏气质吗？对叠叠鸭 IP 特质有加成吗？两条都过才做（[立项判断](./docs/立项判断_做不做.md)），判断的主脑用 [赛博小晚 3.0](https://github.com/cyberxiaowan/cyber-xiaowan)。然后写代码之前先定死 5 件事：**硬约束**（平台、截止、技术、受众、商单规则）、**可复用资产**、**三选一的方向**、**一段话的玩法说明**、**倒推的视频高光**。然后第一版只求从头玩到尾，美术先用现成的，手感先不管。

---

## 工具包里有什么

![工具包地图](./docs/images/kit-map.png)

### 起步模板

![模板结构](./docs/images/template-map.png)

`template/src_template.html` 里，绿色部分已经写好不用动；橙色部分每个游戏不同，代码里搜「【改】」。

### 复盘与回灌：越做越快

![复盘环](./docs/images/loop.png)

每一单结束跑 `retro.py`，自动收集这一单的数据，整理出「回灌清单」。你批准的改进会写回模板、脚本或文档，并记进 [`CHANGELOG.md`](./CHANGELOG.md)。专业叫法：**项目复盘（Retrospective）+ 经验回灌**，整体是**持续改进闭环（PDCA）**。

---

## 五条命令

```bash
cd duck-minigame-kit/tools

# 0 新建项目
python3 new_game.py <项目文件夹> --zh 霓虹寻鸭 --en "Neon Duck Hunt" --id ddy_neon

# 1 冒烟测试（改完代码随时跑）
node smoke_test.js <项目文件夹>/游戏/src.html

# 7 打包 + 上架检查
python3 build_toy.py <项目>/游戏/src.html <项目>/交付包/toy --img-dir <项目>/游戏/img_src \
  --zcool ../fonts/ZCOOLKuaiLe-Regular.ttf --fredoka ../fonts/fredoka-latin-600-normal.woff \
  --cover 封面_4x3.jpg --icon 图标_500.png --zip <项目>/交付包/<游戏名>_Toy包.zip

# 8 复盘
python3 retro.py <项目文件夹>

# 改了流程（docs/workflow.json）后重新出图
python3 diagrams.py
```

需要：python3（`pip install pillow fonttools brotli`）、node。

---

## 文档

| 文档 | 管什么 |
|---|---|
| [主脑：赛博小晚 3.0](./docs/主脑_赛博小晚.md) | 七个 IP 判断点、请求卡、调用方式、方法摘要 |
| [IP 档案](./docs/IP档案.md) | 气质 + IP 特质：主脑判断的唯一标准 |
| [立项判断：做不做](./docs/立项判断_做不做.md) | 两条必过：游戏气质、IP 加成 |
| [定方向：方案卡](./docs/定方向_方案卡.md) | 三个方案 4 张卡，推荐的做精美，`tools/proposal_cards.py` 一键出图 |
| [动效手感标准：弹簧](./docs/动效手感标准_弹簧.md) | 所有小游戏通用：八条动效原则 + 弹簧数值表 + 自查 |
| [小游戏开发流程](./docs/小游戏开发流程_从需求到上线.md) | 完整流程、需求模板、迭代规则 |
| [制作经验](./docs/B站Toy小游戏_制作经验.md) | 打包、性能、美术、界面、彩蛋的技术坑 |
| [叠塔类手感标准](./docs/叠塔类游戏_手感标准.md) | 节奏档位、判定、打击感数值 |
| [鸭子比例规范](./docs/鸭子比例规范.md) | 角色按头对齐 |
| [Agent 接口规范](./docs/叠叠鸭游戏_Agent接口规范.md) | start / brief / act / result |
| [商单质量标准](./docs/商单质量标准.md) | 打分（底线 60，目标 70–80）和必过项 |
| [Toy 上传填表标准](./docs/B站Toy上传_填表标准.md) | 上传页每一栏怎么填 |
| [字体许可](./fonts/字体许可说明.md) | 两款字体都是 OFL 1.1，可商用 |

商单的发布、回填、结算流程（含合作方信息）不在本仓库，见项目文件夹 `04_工作流/B站Toy商单_复盘与下单SOP.md`。

---

制作人 **小金鱼箱子**。「叠叠鸭」是原创 IP，© 罗旭清，作品登记号 鲁作登字-2026-F-00562937。姊妹项目：[IP 游戏宣传 PV 工作台](https://github.com/xiangzi-cyber/ip-game-pv-workflow)。

**许可**：允许个人学习、研究和非商业分享；**商业使用须事先取得作者书面授权**；叠叠鸭的名字和形象不在许可范围内。详见 [LICENSE](./LICENSE)。

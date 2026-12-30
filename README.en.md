[简体中文](README.md) · [English](README.en.md)

# Duck Stack Mini-Game Workbench · duck-minigame-kit

**One person + a team of AIs: a mini-game ready for Bilibili Toy in 3 days.**

Kicked off on the evening of Nov 24, playable the same night, iterated to v0.9 in one afternoon, live on Dec 1. Code that was the same every time became a template, checks we ran every time became scripts, and every mistake became a gate. Your next game starts half done.

**[Play *Stack Duck Co-op* online](https://apiaoqzh.site/duckov/)** · [Hand it to your agent](#hand-it-to-your-agent) · [Promo PV workbench](https://github.com/xiangzi-cyber/ip-game-pv-workflow)

![Gameplay of Duck Stack: 100% Love, built with this workbench](docs/media/game-demo.gif)

**Case study: *Duck Stack: 100% Love*.** A duck swings overhead; tap to drop it. The steadier the stack, the higher the love meter. Prototype on day one, live on Bilibili Toy on Dec 1. The GIF above is real gameplay.

## Hand it to your agent

Send this to the agent you already use (Claude, Codex, Cursor…):

> Please read AGENTS.md in https://github.com/xiangzi-cyber/duck-minigame-kit and walk me through making a mobile mini-game with that process. First ask me what I want to make, who it is for, when it must ship, and whether I already have characters and art; give me three directions and only write code after I pick one. After each version, let me play it and confirm.

The agent follows [`docs/workflow.json`](./docs/workflow.json) step by step and checks the gates at the end of each step. If a gate fails, it tells you which one and how to fix it.

Version: see `VERSION` | Author: 小金鱼箱子 (Xiaojinyu Xiangzi)

> **Readable by humans and agents**: the process lives in one place, [`docs/workflow.json`](./docs/workflow.json). The diagrams below are generated from it; agents should read [`AGENTS.md`](./AGENTS.md) directly.
>
> Most documents and diagrams are in Chinese.

## Built around a "brain"

![Brain and executors](./docs/images/brain.png)

**The brain is Cyber Xiaowan 3.0** ([open-source Skill](https://github.com/cyberxiaowan/cyber-xiaowan)). Seven IP judgments (J0–J6) go to her: whether to make it, which direction, does it look like Duck Stack, is the tone right, how much it adds to the IP, how to talk about it, and what this project leaves behind for the IP. Her standard is the [IP profile](./docs/IP档案.md); 小金鱼箱子 makes the final call. The executors (Claude + this kit) only handle *how*. Protocol: [主脑_赛博小晚.md](./docs/主脑_赛博小晚.md).

![Readable by humans, readable by agents](./docs/images/human-and-agent.png)

---

## The whole process

![Overview](./docs/images/overview.png)

In one line: **lock constraints and the core loop → a playable v0.1 the same night → one change per version → score → ship → retro and feed back**.

| Step | Name | In one line | Diagram |
|---|---|---|---|
| 0 | Kick-off | 0A decide whether to make it (game feel + IP value) → 0B three proposal cards to pick a direction ([proposal cards](./docs/定方向_方案卡.md)), then lock every decision that affects the whole | [view](./docs/images/step-00.png) |
| 1 | v0.1 playable prototype | Just play start to finish: start, play, lose, win, results | [view](./docs/images/step-01.png) |
| 2 | Unified art | Any single frame is recognisably Duck Stack | [view](./docs/images/step-02.png) |
| 3 | Test hooks | Engine and visuals separated; tests and recordings are reproducible | [view](./docs/images/step-03.png) |
| 4 | Feel + motion | 4A turn "feels off" into numbers → 4B a dedicated motion pass (springs) | [view](./docs/images/step-04.png) |
| 5 | UI and bilingual | Chinese and English flows never overflow or overlap | [view](./docs/images/step-05.png) |
| 6 | Score and accept | Reach the line where it can be delivered | [view](./docs/images/step-06.png) |
| 7 | Ship | Toy upload passes on the first try | [view](./docs/images/step-07.png) |
| 8 | Retro and feed back | Turn this project's lessons into the next one's defaults | [view](./docs/images/step-08.png) |

Full description of every step: [`docs/小游戏开发流程_从需求到上线.md`](./docs/小游戏开发流程_从需求到上线.md) (Chinese).

---

## Why the first version is already half done

**Decide first whether to make it**: does it fit the game's feel? Does it add to the Duck Stack IP? Only if both pass ([kick-off check](./docs/立项判断_做不做.md)), judged by [Cyber Xiaowan 3.0](https://github.com/cyberxiaowan/cyber-xiaowan). Then, before any code, lock five things: **hard constraints** (platform, deadline, tech, audience, commission rules), **reusable assets**, **one of three directions**, **a one-paragraph description of play**, and **the video highlights, worked backwards**. The first version only has to play start to finish; use existing art and ignore feel for now.

---

## What's in the kit

![Kit map](./docs/images/kit-map.png)

### Starter template

![Template structure](./docs/images/template-map.png)

In `template/src_template.html`, the green parts are done and stay as they are; the orange parts differ per game. Search the code for 「【改】」("change").

### Retro and feedback: faster every time

![Retro loop](./docs/images/loop.png)

At the end of each project, run `retro.py`. It collects the project's data and drafts a feedback list. Improvements you approve are written back into the template, scripts or docs and recorded in [`CHANGELOG.md`](./CHANGELOG.md). In short: **retrospective + feeding lessons back**, a **continuous-improvement (PDCA) loop**.

---

## Five commands

```bash
cd duck-minigame-kit/tools

# 0 new project
python3 new_game.py <project folder> --zh 霓虹寻鸭 --en "Neon Duck Hunt" --id ddy_neon

# 1 smoke test (run any time you change code)
node smoke_test.js <project folder>/游戏/src.html

# 7 package + pre-upload checks
python3 build_toy.py <project>/游戏/src.html <project>/交付包/toy --img-dir <project>/游戏/img_src \
  --zcool ../fonts/ZCOOLKuaiLe-Regular.ttf --fredoka ../fonts/fredoka-latin-600-normal.woff \
  --cover cover_4x3.jpg --icon icon_500.png --zip <project>/交付包/<game>_Toy.zip

# 8 retro
python3 retro.py <project folder>

# after changing the process (docs/workflow.json), regenerate diagrams
python3 diagrams.py
```

Requires python3 (`pip install pillow fonttools brotli`) and node.

---

## Documents (Chinese)

| Document | Covers |
|---|---|
| [Brain: Cyber Xiaowan 3.0](./docs/主脑_赛博小晚.md) | Seven IP judgment points, request card, how to call, method summary |
| [IP profile](./docs/IP档案.md) | Feel + IP traits: the brain's only standard |
| [Kick-off: make it or not](./docs/立项判断_做不做.md) | Two must-pass checks: game feel, IP value |
| [Direction: proposal cards](./docs/定方向_方案卡.md) | Three proposals on 4 cards; `tools/proposal_cards.py` renders them |
| [Motion standard: springs](./docs/动效手感标准_弹簧.md) | Eight motion principles + spring values + self-check, for every mini-game |
| [Mini-game process](./docs/小游戏开发流程_从需求到上线.md) | Full process, brief template, iteration rules |
| [Lessons learned](./docs/B站Toy小游戏_制作经验.md) | Packaging, performance, art, UI and easter-egg pitfalls |
| [Stacking-game feel](./docs/叠塔类游戏_手感标准.md) | Tempo tiers, judgement windows, impact values |
| [Duck proportions](./docs/鸭子比例规范.md) | Align characters by head size |
| [Agent interface](./docs/叠叠鸭游戏_Agent接口规范.md) | start / brief / act / result |
| [Commission quality bar](./docs/商单质量标准.md) | Scoring (floor 60, target 70–80) and must-pass items |
| [Toy upload form](./docs/B站Toy上传_填表标准.md) | How to fill every field on the upload page |
| [Font licences](./fonts/字体许可说明.md) | Both fonts are OFL 1.1, commercial use allowed |

Commission publishing, reporting and settlement (which include partner information) are not in this repository.

---

Made by **小金鱼箱子**. "Duck Stack" (叠叠鸭) is an original IP, © 小金鱼箱子, copyright registered, all rights reserved. Sister project: [IP game promo PV workbench](https://github.com/xiangzi-cyber/ip-game-pv-workflow).

**License**: free for personal learning, research and non-commercial sharing; **commercial use requires the author's prior written permission**; the Duck Stack name and character are not licensed. See [LICENSE](./LICENSE).

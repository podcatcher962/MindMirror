# MindMirror v1.2

> 人格镜像 · 直指人心的深度问答 — 网页版 + 安卓版 / Soul Mirror · Piercing Self-Knowledge Quiz — Web + Android

[中文](#中文) | [English](#english)

---

## 中文

### 简介

MindMirror 是一款人格探索问答游戏：每次从 42 题题库随机抽取 8 道题，每题 8 个选项（A-H）。没有标准答案、没有对错——你选什么，就照见什么样的你。答完后生成六大维度人格画像与深度分析：不讨好、不敷衍，直指人心。

### 本版新增（v1.2）

- 🖼 **存成一张图**：1080×1440 竖版人格卡，直接发朋友圈/小红书。卡面含人格代号、一句判词、六维雷达、六维百分比、最强维度、彩蛋称号。亮色（宣纸）与深色（墨紫）两套卡面，一键切换。
- 📱 **安卓版**：64 KB，离线可玩，功能与网页版一致
- 修正英文版署名（旧化名统一为 Lanlan Eternal）
- 首页与文案补齐「答完能存图」的说明

### 🚀 在线体验 & 版本

| 版本 | 适用平台 | 文件 |
|------|------|------|
| 🌐 **在线版** | 浏览器即开即玩 | [podcatcher962.github.io/MindMirror](https://podcatcher962.github.io/MindMirror/) |
| 📱 **安卓版** | Android | MindMirror.apk（64 KB，离线） |
| 🌐 **Web 单文件** | 浏览器通用 / 可离线 | mindmirror.html |
| 💻 **桌面版** | Windows (.exe) | MindMirror.exe（11 MB，仍为 v1.1，无存图） |

> 桌面版是 tkinter 原生的旧版本，尚未跟进 v1.2 的人格卡功能；手机上或浏览器里打开功能最全。

### 功能

- 🖼 **人格卡导出**：1080×1440，亮/暗双卡面，长按即可保存到相册
- 🎲 42 题题库 × 8 选项，每次随机 8 题（组合超 1 亿种）
- 🧭 六大维度：好奇心 / 知识广度 / 批判思维 / 同理心 / 勇气 / 远见
- 🔮 总分 + 百分比 + 六维条形图 + **六维雷达图**
- 🏷 **人格代号**：按最高维度命名（探界者/活字典/清醒者/共情者/行动派/谋略家）
- 📋 **一键复制分享文案**（发圈/发给好友直接测）
- 📜 **历史结果对比**：与上次测试对比，看自己变了多少
- 💾 **导出报告**（TXT / 打印存 PDF）
- 🥚 **隐藏彩蛋**：高分觉醒者 / 低分松弛大师 / 维度满分极致称号
- ✍️ 每维三级评价（高/中/低），含尖锐建议与真实褒扬
- 📖 题库涵盖：人格 / 时事 / 科技 / 历史 / 经济 / 哲学 / 社会
- 🌐 中英双语（菜单/界面/分析/卡片一键切换）
- 🔒 纯本地运行，不联网不上传，答题进度本地保存

### 免责声明

1. MindMirror 为人格探索与知识问答游戏，非心理学诊断工具。
2. 分析内容仅供娱乐与自我反思。
3. 所有题目、评分与分析均由开发者设计。
4. 若分析引发不适，建议暂停并寻求专业心理咨询。
5. 本软件按原样（AS-IS）提供，不提供任何明示或暗示的担保。

### 技术

- Web 版：纯 HTML + CSS + JS，单文件无依赖；人格卡用 Canvas 2D 现场绘制，不加载任何图片素材
- 安卓版：WebView 套壳，assets 内嵌同一份 HTML
- 桌面版：Python 3 + tkinter，单文件 11MB（PyInstaller 打包）

### 关于

GitHub: https://github.com/podcatcher962/MindMirror
© 永远的兰兰

---

## English

### Overview

MindMirror is a personality exploration quiz. Each round draws 8 random questions from a 42-question bank, 8 options each (A-H). There are no right answers — whatever you pick reflects who you are. After answering, you receive a 6-dimension personality portrait with sharp, honest analysis. No flattery, no filler.

### What's new (v1.2)

- 🖼 **Save as an image**: a 1080×1440 portrait card you can post anywhere. Contains persona name, one-line verdict, radar, six percentages, top dimension and easter-egg title. Light (paper) and dark (ink) card faces, one tap to switch.
- 📱 **Android build**: 64 KB, works offline, same features as web.
- Fixed the old pen name in the English About/Disclaimer text.

### 🚀 Play Online & Editions

| Edition | Platforms | File |
|------|------|------|
| 🌐 **Online** | Play in browser instantly | [podcatcher962.github.io/MindMirror](https://podcatcher962.github.io/MindMirror/) |
| 📱 **Android** | Android | MindMirror.apk (64 KB, offline) |
| 🌐 **Web single-file** | Any browser / offline | mindmirror.html |
| 💻 **Desktop** | Windows (.exe) | MindMirror.exe (11 MB, still v1.1, no card export) |

### Features

- 🖼 **Portrait card export**: 1080×1440, light/dark faces, long-press to save
- 🎲 42-question bank × 8 options, 8 random per round (100M+ combinations)
- 🧭 6 dimensions: Curiosity / Knowledge / Critical / Empathy / Courage / Vision
- 🔮 Total score + percentage + 6-dimension bar chart + **radar chart**
- 🏷 **Persona names**: Explorer / Encyclopedia / Skeptic / Empath / Doer / Visionary
- 📋 **1-click share text** (send to friends, they play instantly)
- 📜 **History compare**: how much you changed vs your last test
- 💾 **Export report** (TXT / print to PDF)
- 🥚 **Hidden easter eggs**: Awakened / Chill Master / Extreme titles
- ✍️ Three-level evaluation per dimension, with honest advice and real praise
- 📖 Topics: personality / current affairs / tech / history / economics / philosophy / society
- 🌐 Bilingual (menu, UI, analysis and card)
- 🔒 Fully local: no network, no upload, progress saved on device

### Disclaimer

1. MindMirror is a personality game, not a diagnostic tool.
2. Analysis is for entertainment and self-reflection only.
3. All questions, scoring and text are authored by the developer.
4. If the analysis upsets you, please pause and seek professional help if needed.
5. Provided AS-IS, without warranty of any kind.

### Tech

- Web: pure HTML + CSS + JS, single file, no dependency; the card is drawn live with Canvas 2D — no image assets loaded
- Android: WebView shell embedding the same HTML
- Desktop: Python 3 + tkinter, 11MB single exe (PyInstaller)

### About

GitHub: https://github.com/podcatcher962/MindMirror
© Lanlan Eternal

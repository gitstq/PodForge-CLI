<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Cross Platform">
  <img src="https://img.shields.io/badge/Dependencies-Zero%20Core-orange.svg" alt="Zero Dependencies">
</p>

<h1 align="center">🎙️ PodForge-CLI</h1>

<p align="center">
  <strong>Lightweight Terminal AI Podcast Intelligent Generation Engine</strong><br>
  轻量级终端AI播客智能生成引擎
</p>

<p align="center">
  <a href="#-简体中文">简体中文</a> •
  <a href="#-繁體中文">繁體中文</a> •
  <a href="#-english">English</a>
</p>

---

<a id="-简体中文"></a>

## 🎉 项目介绍

**PodForge-CLI** 是一款轻量级终端AI播客智能生成引擎，能够将任何文本内容（文章、笔记、网页、文档）转化为专业级双人对话式播客脚本和音频。

灵感来源于 Google Notebook LM 的播客生成功能，但作为完全独立自研的终端原生工具，提供更灵活的配置、更丰富的风格选择和更广泛的平台兼容性。

### 🌟 核心差异化亮点

- **零核心依赖** — 仅需 Python 3.8+，无需安装任何第三方库即可使用脚本生成功能
- **多源输入支持** — 支持 Markdown、TXT、HTML、JSON、CSV、URL 及纯文本
- **四种播客风格** — 对话式、教育式、故事式、技术式，满足不同场景需求
- **多语言TTS引擎** — 内置 edge-tts（微软Edge TTS）和 pyttsx3 双引擎支持
- **10+语言声音** — 中文、英文、日文、韩文、西班牙语、法语、德语等
- **智能语言检测** — 自动识别输入内容的语言，匹配最佳TTS声音
- **播客元数据生成** — 自动生成 RSS 兼容的播客元数据和章节标记
- **音频智能合并** — 支持带间隔、片头片尾的音频合并，可生成 M3U 播放列表

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📖 **多格式输入** | 支持 Markdown、TXT、HTML、JSON、CSV、URL、纯文本 |
| ✍️ **智能脚本生成** | 自动将内容转化为自然流畅的双主持人对话脚本 |
| 🎭 **四种风格** | 对话式 (Conversational)、教育式 (Educational)、故事式 (Storytelling)、技术式 (Technical) |
| 🎙️ **双TTS引擎** | edge-tts（高质量在线）+ pyttsx3（离线本地） |
| 🌍 **多语言支持** | 中文、英文、日文、韩文、西班牙语、法语、德语、葡萄牙语等 |
| 🔍 **语言自动检测** | 智能识别中/英/日/韩等语言，自动匹配声音 |
| 🔊 **音频合并** | 支持带间隔、片头片尾的专业音频合并 |
| 📋 **元数据生成** | 自动生成 RSS 兼容的播客元数据和章节标记 |
| 🎛️ **灵活配置** | 语速、声音、风格、格式均可自定义 |
| 📦 **零依赖核心** | 脚本生成功能无需安装任何第三方库 |
| 🧪 **完整测试** | 31个单元测试，覆盖所有核心模块 |

---

## 🚀 快速开始

### 环境要求

- **Python 3.8+** （核心功能）
- **edge-tts** （可选，高质量TTS语音）
- **pydub + ffmpeg** （可选，音频合并功能）

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/PodForge-CLI.git
cd PodForge-CLI

# 基础安装（仅脚本生成，零依赖）
pip install -e .

# 完整安装（含TTS和音频合并）
pip install -e ".[full]"

# 或仅安装TTS引擎
pip install -e ".[tts]"
```

### 一键生成播客

```bash
# 从Markdown文件生成完整播客
PYTHONPATH=src python -m podforge generate --input article.md

# 从URL生成播客
PYTHONPATH=src python -m podforge generate --input https://example.com/article

# 从纯文本生成播客（自定义风格和语言）
PYTHONPATH=src python -m podforge generate --input "Your content here..." --style educational --lang en-US
```

### 仅生成脚本

```bash
# 生成对话式脚本
PYTHONPATH=src python -m podforge script --input notes.md

# 生成教育式脚本并保存
PYTHONPATH=src python -m podforge script --input article.md --style educational --output podcast_script.txt

# 生成故事式脚本（限制对话轮数）
PYTHONPATH=src python -m podforge script --input story.txt --style storytelling --max-turns 20
```

### TTS语音合成

```bash
# 使用默认声音合成音频
PYTHONPATH=src python -m podforge tts --script podcast_script.txt

# 自定义声音和语速
PYTHONPATH=src python -m podforge tts --script podcast_script.txt --voice1 zh-CN-XiaoxiaoNeural --voice2 zh-CN-YunxiNeural --speed 1.2

# 查看可用声音列表
PYTHONPATH=src python -m podforge list-voices --lang zh-CN
```

### 音频合并

```bash
# 合并音频片段
PYTHONPATH=src python -m podforge merge --audio-dir ./audio_segments --output podcast.mp3

# 带片头片尾的合并
PYTHONPATH=src python -m podforge merge --audio-dir ./audio_segments --intro intro.mp3 --outro outro.mp3 --gap 1.0
```

---

## 📖 详细使用指南

### 子命令一览

| 命令 | 功能 | 核心依赖 |
|------|------|----------|
| `generate` | 完整播客生成流水线 | edge-tts |
| `script` | 仅生成播客脚本 | 无 |
| `tts` | 脚本转音频 | edge-tts / pyttsx3 |
| `merge` | 音频片段合并 | pydub |
| `meta` | 生成播客元数据 | 无 |
| `list-voices` | 列出可用TTS声音 | edge-tts |
| `version` | 显示版本信息 | 无 |

### 播客风格说明

| 风格 | 主持人 | 适用场景 |
|------|--------|----------|
| `conversational` | Alex & Sam | 日常讨论、资讯分享、轻松话题 |
| `educational` | Professor & Student | 知识讲解、课程内容、教学场景 |
| `storytelling` | Narrator & Commentator | 故事讲述、案例分析、历史回顾 |
| `technical` | Engineer & Analyst | 技术分析、代码讲解、工程讨论 |

### 支持的输入格式

| 格式 | 扩展名 | 说明 |
|------|--------|------|
| Markdown | `.md` `.markdown` | 自动去除格式标记 |
| 纯文本 | `.txt` | 直接读取 |
| HTML | `.html` `.htm` | 自动去除标签 |
| JSON | `.json` | 智能提取文本字段 |
| CSV | `.csv` | 提取所有字段内容 |
| URL | `http://` `https://` | 自动抓取网页内容 |
| 纯文本 | 直接输入 | 50字符以上即可 |

### 输出结构

```
podcast_output/
├── podcast_script.txt      # 播客脚本
├── metadata.json           # 播客元数据
├── podcast.mp3             # 合并后的播客音频
└── audio_segments/          # 单独的音频片段
    ├── segment_0001_Host_A.mp3
    ├── segment_0002_Host_B.mp3
    └── ...
```

---

## 💡 设计思路与迭代规划

### 设计理念

PodForge-CLI 的核心理念是 **"内容即播客"** — 让任何文本内容都能以最简单的方式转化为专业的播客音频。我们坚持以下设计原则：

1. **零门槛启动** — 核心功能无需任何第三方依赖
2. **渐进式增强** — 按需安装TTS引擎和音频处理工具
3. **终端原生** — 完全在终端中运行，适合开发者工作流
4. **模块化架构** — 每个子命令独立可用，可灵活组合

### 技术选型

- **Python 3.8+** — 最大兼容性，覆盖绝大多数环境
- **argparse** — 标准库CLI框架，零依赖
- **edge-tts** — 微软Edge TTS，免费高质量多语言语音
- **pydub** — 成熟的Python音频处理库

### 后续迭代计划

- [ ] 🔌 集成更多TTS引擎（Google TTS、Azure TTS、OpenAI TTS）
- [ ] 🤖 AI驱动的脚本优化（接入LLM API生成更自然的对话）
- [ ] 🎵 背景音乐自动添加
- [ ] 📊 播客质量评分系统
- [ ] 🌐 Web UI界面
- [ ] 📱 RSS Feed自动发布

---

## 📦 打包与部署

### pip安装

```bash
pip install git+https://github.com/gitstq/PodForge-CLI.git
```

### 从源码运行

```bash
git clone https://github.com/gitstq/PodForge-CLI.git
cd PodForge-CLI
PYTHONPATH=src python -m podforge --help
```

### 运行测试

```bash
cd PodForge-CLI
PYTHONPATH=src python -m unittest tests.test_core -v
```

### 兼容环境

| 环境 | 支持状态 |
|------|----------|
| Python 3.8+ | ✅ 完全支持 |
| Windows 10/11 | ✅ 完全支持 |
| macOS 12+ | ✅ 完全支持 |
| Linux (Ubuntu/Debian/CentOS) | ✅ 完全支持 |
| WSL2 | ✅ 完全支持 |

---

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/your-feature`)
3. 提交更改 (`git commit -m 'feat: add your feature'`)
4. 推送到分支 (`git push origin feature/your-feature`)
5. 创建 Pull Request

提交规范遵循 Angular Convention：
- `feat:` 新功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

<a id="-繁體中文"></a>

## 🎉 專案介紹

**PodForge-CLI** 是一款輕量級終端AI播客智慧生成引擎，能夠將任何文字內容（文章、筆記、網頁、文件）轉化為專業級雙人對話式播客腳本和音訊。

靈感來源於 Google Notebook LM 的播客生成功能，但作為完全獨立自研的終端原生工具，提供更靈活的配置、更豐富的風格選擇和更廣泛的平台相容性。

### 🌟 核心差異化亮點

- **零核心依賴** — 僅需 Python 3.8+，無需安裝任何第三方庫即可使用腳本生成功能
- **多源輸入支援** — 支援 Markdown、TXT、HTML、JSON、CSV、URL 及純文字
- **四種播客風格** — 對話式、教育式、故事式、技術式，滿足不同場景需求
- **多語言TTS引擎** — 內建 edge-tts（微軟Edge TTS）和 pyttsx3 雙引擎支援
- **10+語言聲音** — 中文、英文、日文、韓文、西班牙語、法語、德語等
- **智慧語言偵測** — 自動識別輸入內容的語言，匹配最佳TTS聲音
- **播客元資料生成** — 自動生成 RSS 相容的播客元資料和章節標記
- **音訊智慧合併** — 支援帶間隔、片頭片尾的音訊合併，可生成 M3U 播放清單

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📖 **多格式輸入** | 支援 Markdown、TXT、HTML、JSON、CSV、URL、純文字 |
| ✍️ **智慧腳本生成** | 自動將內容轉化為自然流暢的雙主持人對話腳本 |
| 🎭 **四種風格** | 對話式、教育式、故事式、技術式 |
| 🎙️ **雙TTS引擎** | edge-tts（高品質線上）+ pyttsx3（離線本地） |
| 🌍 **多語言支援** | 中文、英文、日文、韓文、西班牙語、法語、德語、葡萄牙語等 |
| 🔍 **語言自動偵測** | 智慧識別中/英/日/韓等語言，自動匹配聲音 |
| 🔊 **音訊合併** | 支援帶間隔、片頭片尾的專業音訊合併 |
| 📋 **元資料生成** | 自動生成 RSS 相容的播客元資料和章節標記 |
| 🎛️ **靈活配置** | 語速、聲音、風格、格式均可自訂 |
| 📦 **零依賴核心** | 腳本生成功能無需安裝任何第三方庫 |
| 🧪 **完整測試** | 31個單元測試，覆蓋所有核心模組 |

---

## 🚀 快速開始

### 環境要求

- **Python 3.8+**（核心功能）
- **edge-tts**（可選，高品質TTS語音）
- **pydub + ffmpeg**（可選，音訊合併功能）

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/PodForge-CLI.git
cd PodForge-CLI

# 基礎安裝（僅腳本生成，零依賴）
pip install -e .

# 完整安裝（含TTS和音訊合併）
pip install -e ".[full]"
```

### 一鍵生成播客

```bash
# 從Markdown檔案生成完整播客
PYTHONPATH=src python -m podforge generate --input article.md

# 從URL生成播客
PYTHONPATH=src python -m podforge generate --input https://example.com/article

# 自訂風格和語言
PYTHONPATH=src python -m podforge generate --input "Your content..." --style educational --lang en-US
```

---

## 📖 詳細使用指南

### 子命令一覽

| 命令 | 功能 | 核心依賴 |
|------|------|----------|
| `generate` | 完整播客生成流水線 | edge-tts |
| `script` | 僅生成播客腳本 | 無 |
| `tts` | 腳本轉音訊 | edge-tts / pyttsx3 |
| `merge` | 音訊片段合併 | pydub |
| `meta` | 生成播客元資料 | 無 |
| `list-voices` | 列出可用TTS聲音 | edge-tts |
| `version` | 顯示版本資訊 | 無 |

### 播客風格說明

| 風格 | 主持人 | 適用場景 |
|------|--------|----------|
| `conversational` | Alex & Sam | 日常討論、資訊分享、輕鬆話題 |
| `educational` | Professor & Student | 知識講解、課程內容、教學場景 |
| `storytelling` | Narrator & Commentator | 故事講述、案例分析、歷史回顧 |
| `technical` | Engineer & Analyst | 技術分析、程式碼講解、工程討論 |

---

## 💡 設計思路與迭代規劃

### 設計理念

PodForge-CLI 的核心理念是 **「內容即播客」** — 讓任何文字內容都能以最簡單的方式轉化為專業的播客音訊。

### 後續迭代計劃

- [ ] 🔌 整合更多TTS引擎（Google TTS、Azure TTS、OpenAI TTS）
- [ ] 🤖 AI驅動的腳本優化（接入LLM API生成更自然的對話）
- [ ] 🎵 背景音樂自動添加
- [ ] 📊 播客品質評分系統
- [ ] 🌐 Web UI介面
- [ ] 📱 RSS Feed自動發布

---

## 🤝 貢獻指南

歡迎貢獻程式碼！請遵循 [CONTRIBUTING.md](CONTRIBUTING.md) 中的規範。

---

## 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

<a id="-english"></a>

## 🎉 Introduction

**PodForge-CLI** is a lightweight terminal AI podcast intelligent generation engine that transforms any text content (articles, notes, web pages, documents) into professional dual-host dialogue podcast scripts and audio.

Inspired by Google Notebook LM's podcast generation feature, but built as a fully independent, terminal-native tool with more flexible configuration, richer style options, and broader platform compatibility.

### 🌟 Key Differentiators

- **Zero Core Dependencies** — Only Python 3.8+ required; script generation works without any third-party libraries
- **Multi-Source Input** — Supports Markdown, TXT, HTML, JSON, CSV, URLs, and raw text
- **Four Podcast Styles** — Conversational, Educational, Storytelling, and Technical for different scenarios
- **Dual TTS Engines** — Built-in edge-tts (Microsoft Edge TTS) and pyttsx3 support
- **10+ Language Voices** — Chinese, English, Japanese, Korean, Spanish, French, German, and more
- **Smart Language Detection** — Automatically identifies content language and selects the best voice
- **Podcast Metadata Generation** — Auto-generates RSS-compatible metadata and chapter markers
- **Intelligent Audio Merging** — Supports merging with gaps, intro/outro, and M3U playlist generation

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📖 **Multi-Format Input** | Markdown, TXT, HTML, JSON, CSV, URL, raw text |
| ✍️ **Smart Script Generation** | Transforms content into natural dual-host dialogue scripts |
| 🎭 **Four Styles** | Conversational, Educational, Storytelling, Technical |
| 🎙️ **Dual TTS Engines** | edge-tts (high-quality online) + pyttsx3 (offline local) |
| 🌍 **Multi-Language** | Chinese, English, Japanese, Korean, Spanish, French, German, Portuguese |
| 🔍 **Auto Language Detection** | Smart detection of Chinese/English/Japanese/Korean |
| 🔊 **Audio Merging** | Professional merging with gaps, intro/outro support |
| 📋 **Metadata Generation** | RSS-compatible metadata and chapter markers |
| 🎛️ **Flexible Config** | Customizable speed, voice, style, format |
| 📦 **Zero Dependencies Core** | Script generation needs no third-party libraries |
| 🧪 **Full Test Coverage** | 31 unit tests covering all core modules |

---

## 🚀 Quick Start

### Requirements

- **Python 3.8+** (core functionality)
- **edge-tts** (optional, for high-quality TTS)
- **pydub + ffmpeg** (optional, for audio merging)

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/PodForge-CLI.git
cd PodForge-CLI

# Basic install (script generation only, zero dependencies)
pip install -e .

# Full install (with TTS and audio merging)
pip install -e ".[full]"

# Or TTS engine only
pip install -e ".[tts]"
```

### Generate a Podcast in One Command

```bash
# Generate a complete podcast from a Markdown file
PYTHONPATH=src python -m podforge generate --input article.md

# Generate from a URL
PYTHONPATH=src python -m podforge generate --input https://example.com/article

# Custom style and language
PYTHONPATH=src python -m podforge generate --input "Your content here..." --style educational --lang en-US
```

### Generate Script Only

```bash
# Generate conversational script
PYTHONPATH=src python -m podforge script --input notes.md

# Generate educational script and save to file
PYTHONPATH=src python -m podforge script --input article.md --style educational --output podcast_script.txt

# Generate storytelling script with turn limit
PYTHONPATH=src python -m podforge script --input story.txt --style storytelling --max-turns 20
```

### TTS Synthesis

```bash
# Synthesize audio with default voices
PYTHONPATH=src python -m podforge tts --script podcast_script.txt

# Custom voices and speed
PYTHONPATH=src python -m podforge tts --script podcast_script.txt --voice1 en-US-JennyNeural --voice2 en-US-GuyNeural --speed 1.2

# List available voices
PYTHONPATH=src python -m podforge list-voices --lang en-US
```

### Audio Merging

```bash
# Merge audio segments
PYTHONPATH=src python -m podforge merge --audio-dir ./audio_segments --output podcast.mp3

# With intro and outro
PYTHONPATH=src python -m podforge merge --audio-dir ./audio_segments --intro intro.mp3 --outro outro.mp3 --gap 1.0
```

---

## 📖 Detailed Usage Guide

### Commands Overview

| Command | Function | Core Dependency |
|---------|----------|-----------------|
| `generate` | Full podcast generation pipeline | edge-tts |
| `script` | Generate podcast script only | None |
| `tts` | Convert script to audio | edge-tts / pyttsx3 |
| `merge` | Merge audio segments | pydub |
| `meta` | Generate podcast metadata | None |
| `list-voices` | List available TTS voices | edge-tts |
| `version` | Show version info | None |

### Podcast Styles

| Style | Hosts | Best For |
|-------|-------|----------|
| `conversational` | Alex & Sam | Casual discussions, news sharing, light topics |
| `educational` | Professor & Student | Knowledge explanation, course content, teaching |
| `storytelling` | Narrator & Commentator | Story narration, case studies, historical reviews |
| `technical` | Engineer & Analyst | Technical analysis, code walkthroughs, engineering |

### Supported Input Formats

| Format | Extensions | Description |
|--------|-----------|-------------|
| Markdown | `.md` `.markdown` | Auto-strips formatting |
| Plain Text | `.txt` | Direct reading |
| HTML | `.html` `.htm` | Auto-strips tags |
| JSON | `.json` | Smart text field extraction |
| CSV | `.csv` | Extracts all field content |
| URL | `http://` `https://` | Auto-fetches web content |
| Raw Text | Direct input | 50+ characters required |

### Output Structure

```
podcast_output/
├── podcast_script.txt      # Podcast script
├── metadata.json           # Podcast metadata
├── podcast.mp3             # Merged podcast audio
└── audio_segments/          # Individual audio segments
    ├── segment_0001_Host_A.mp3
    ├── segment_0002_Host_B.mp3
    └── ...
```

---

## 💡 Design Philosophy & Roadmap

### Design Philosophy

PodForge-CLI's core philosophy is **"Content is Podcast"** — making it effortless to transform any text content into professional podcast audio. We adhere to these principles:

1. **Zero Barrier to Entry** — Core functionality requires no third-party dependencies
2. **Progressive Enhancement** — Install TTS engines and audio tools as needed
3. **Terminal Native** — Runs entirely in the terminal, optimized for developer workflows
4. **Modular Architecture** — Each subcommand works independently and can be flexibly combined

### Roadmap

- [ ] 🔌 Integrate more TTS engines (Google TTS, Azure TTS, OpenAI TTS)
- [ ] 🤖 AI-driven script optimization (LLM API integration for natural dialogue)
- [ ] 🎵 Automatic background music addition
- [ ] 📊 Podcast quality scoring system
- [ ] 🌐 Web UI interface
- [ ] 📱 Automatic RSS Feed publishing

---

## 📦 Packaging & Deployment

### pip Install

```bash
pip install git+https://github.com/gitstq/PodForge-CLI.git
```

### Run from Source

```bash
git clone https://github.com/gitstq/PodForge-CLI.git
cd PodForge-CLI
PYTHONPATH=src python -m podforge --help
```

### Run Tests

```bash
cd PodForge-CLI
PYTHONPATH=src python -m unittest tests.test_core -v
```

### Compatible Environments

| Environment | Status |
|-------------|--------|
| Python 3.8+ | ✅ Fully supported |
| Windows 10/11 | ✅ Fully supported |
| macOS 12+ | ✅ Fully supported |
| Linux (Ubuntu/Debian/CentOS) | ✅ Fully supported |
| WSL2 | ✅ Fully supported |

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'feat: add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Create a Pull Request

Commit conventions follow the Angular Convention:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

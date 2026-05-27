<div align="center">

# 🧠 GitMind-CLI

**智能Git提交信息生成器**

*Intelligent Git Commit Message Generator*

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Zero-Dependencies-orange.svg)]()

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

</div>

---

## 简体中文

### 🎉 项目介绍

**GitMind-CLI** 是一个轻量级、零依赖的终端工具，利用AI大模型自动生成语义化、规范的Git提交信息。

#### 💡 解决的核心痛点

- 😫 每次写Git提交信息都要绞尽脑汁
- 😵 团队成员提交信息风格不统一，难以阅读
- 😰 忘记遵循Conventional Commits规范
- 🤖 想要AI辅助但不想使用复杂的工具

#### ✨ 自研差异化亮点

1. **🚀 零依赖** - 纯Python标准库实现，无需安装任何第三方包
2. **🌐 多LLM支持** - 支持OpenAI、Claude、Gemini、DeepSeek等主流模型
3. **🎯 智能分析** - 自动分析代码变更，生成精准的提交描述
4. **📋 规范约束** - 内置Conventional Commits规范，确保提交信息标准化
5. **💬 交互式编辑** - 美观的TUI界面，支持确认、编辑、重新生成
6. **🇨🇳 中文优化** - 针对中文开发者优化的提示词和输出格式

---

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🤖 **AI驱动** | 基于GPT/Claude/Gemini等大模型智能生成提交信息 |
| 📦 **零依赖** | 纯Python标准库，单文件可直接运行 |
| 🎨 **多主题** | 支持表情符号前缀，让提交历史更生动 |
| 🔧 **可配置** | 支持多种AI提供商和自定义API地址 |
| 🖥️ **交互式** | 美观的终端界面，支持交互式确认和编辑 |
| 🌍 **多语言** | 支持中文和英文输出 |
| ⚡ **轻量级** | 启动快速，响应迅速 |
| 🔒 **安全** | 支持环境变量配置API密钥 |

---

### 🚀 快速开始

#### 环境要求

- **Python** 3.7 或更高版本
- **Git** 任意版本
- **API密钥** (OpenAI/Claude/Gemini/DeepSeek)

#### 安装步骤

**方式一：使用安装脚本（推荐）**

```bash
# 克隆仓库
git clone https://github.com/yourusername/gitmind-cli.git
cd gitmind-cli

# 运行安装脚本
chmod +x install.sh
./install.sh
```

**方式二：手动安装**

```bash
# 直接复制脚本
sudo cp gitmind.py /usr/local/bin/gitmind
sudo chmod +x /usr/local/bin/gitmind

# 或使用pip安装
pip install gitmind-cli
```

**方式三：本地运行**

```bash
# 无需安装，直接运行
python3 gitmind.py
```

#### 配置向导

```bash
# 运行配置向导
gitmind --setup
```

配置向导会引导你：
1. ⚙️ 选择AI提供商（OpenAI/Claude/Gemini/DeepSeek）
2. 🔑 设置API密钥（支持环境变量）
3. 🌐 选择输出语言（中文/英文）
4. 🔧 配置自定义API地址（可选）

#### 快速使用

```bash
# 进入Git仓库
cd your-project

# 暂存变更
git add .

# 生成提交信息（交互式）
gitmind

# 自动生成并提交
gitmind -a

# 添加上下文生成更精准的提交信息
gitmind -m "修复了用户登录相关的bug"
```

---

### 📖 详细使用指南

#### 命令参数

```bash
gitmind [选项]

选项:
  -h, --help            显示帮助信息
  -a, --auto            自动生成并提交（跳过确认）
  -m, --message TEXT    添加上下文信息
  --setup               运行配置向导
  --config              显示当前配置
  --types               显示提交类型说明
  -v, --version         显示版本信息
```

#### 使用示例

**示例1：基础使用**
```bash
# 暂存文件
git add src/main.py

# 交互式生成提交信息
gitmind

# 输出示例：
# 📝 生成的提交信息:
# ────────────────────────────────────────────────────────────
# 新功能 / New feature
#
# ✨ feat(main): add user authentication
# ────────────────────────────────────────────────────────────
#
# 选项:
#   [y] - 确认提交
#   [e] - 编辑
#   [r] - 重新生成
#   [n] - 取消
```

**示例2：自动提交**
```bash
# CI/CD场景中使用
git add .
gitmind -a
```

**示例3：添加上下文**
```bash
# 提供额外上下文以获得更精准的提交信息
gitmind -m "这次修改主要优化了数据库查询性能"
```

#### 环境变量配置

```bash
# OpenAI
export OPENAI_API_KEY="sk-xxxxxxxx"

# Anthropic Claude
export ANTHROPIC_API_KEY="sk-ant-xxxxxxxx"

# Google Gemini
export GEMINI_API_KEY="xxxxxxxx"

# DeepSeek
export DEEPSEEK_API_KEY="sk-xxxxxxxx"
```

---

### 💡 设计思路与迭代规划

#### 🎯 设计理念

GitMind-CLI的设计遵循以下原则：

1. **极简主义** - 只做一件事，但把它做好
2. **零依赖** - 减少安装和使用门槛
3. **开发者优先** - 针对开发者日常痛点设计
4. **可扩展** - 支持多种AI提供商，易于扩展

#### 🔮 后续迭代计划

- [ ] 支持GitHub/GitLab Issue关联
- [ ] 添加更多提交模板
- [ ] 支持批量提交信息生成
- [ ] 添加提交信息历史分析
- [ ] 支持团队共享配置
- [ ] 添加更多语言支持

#### 🤝 社区贡献

欢迎提交Issue和PR！贡献方式：

1. Fork本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交变更 (`git commit -m 'Add some AmazingFeature'`)
4. 推送分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

---

### 📦 打包与部署

#### 构建分发包

```bash
# 安装构建工具
pip install build twine

# 构建
python -m build

# 发布到PyPI
python -m twine upload dist/*
```

#### 本地开发

```bash
# 克隆仓库
git clone https://github.com/yourusername/gitmind-cli.git
cd gitmind-cli

# 运行测试
python -m pytest tests/

# 本地运行
python gitmind.py --help
```

---

### 📋 提交类型说明

| 类型 | 表情 | 说明 |
|------|------|------|
| feat | ✨ | 新功能 |
| fix | 🐛 | 修复bug |
| docs | 📚 | 文档更新 |
| style | 💎 | 代码格式 |
| refactor | ♻️ | 代码重构 |
| perf | ⚡ | 性能优化 |
| test | 🧪 | 测试相关 |
| chore | 🔧 | 构建/工具 |
| ci | 🚀 | CI/CD配置 |
| build | 📦 | 构建系统 |
| revert | ⏪ | 回滚变更 |

---

### 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 繁體中文

### 🎉 專案介紹

**GitMind-CLI** 是一個輕量級、零依賴的終端工具，利用AI大模型自動生成語義化、規範的Git提交資訊。

#### 💡 解決的核心痛點

- 😫 每次寫Git提交資訊都要絞盡腦汁
- 😵 團隊成員提交資訊風格不統一，難以閱讀
- 😰 忘記遵循Conventional Commits規範
- 🤖 想要AI輔助但不想使用複雜的工具

---

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🤖 **AI驅動** | 基於GPT/Claude/Gemini等大模型智能生成提交資訊 |
| 📦 **零依賴** | 純Python標準庫，單檔案可直接運行 |
| 🎨 **多主題** | 支援表情符號前綴，讓提交歷史更生動 |
| 🔧 **可配置** | 支援多種AI提供商和自定義API地址 |
| 🖥️ **互動式** | 美觀的終端介面，支援互動式確認和編輯 |
| 🌍 **多語言** | 支援中文和英文輸出 |

---

### 🚀 快速開始

#### 安裝

```bash
# 克隆倉庫
git clone https://github.com/yourusername/gitmind-cli.git
cd gitmind-cli

# 運行安裝腳本
chmod +x install.sh
./install.sh
```

#### 配置

```bash
# 運行配置嚮導
gitmind --setup
```

#### 使用

```bash
# 暫存變更
git add .

# 生成提交資訊
gitmind

# 自動提交
gitmind -a
```

---

## English

### 🎉 Introduction

**GitMind-CLI** is a lightweight, zero-dependency terminal tool that uses AI large language models to automatically generate semantic, conventional Git commit messages.

#### 💡 Pain Points Solved

- 😫 Struggling to write meaningful Git commit messages every time
- 😵 Inconsistent commit message styles across team members
- 😰 Forgetting to follow Conventional Commits specification
- 🤖 Wanting AI assistance without complex tools

---

### ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI-Powered** | Generate commit messages using GPT/Claude/Gemini |
| 📦 **Zero Dependencies** | Pure Python standard library, single-file executable |
| 🎨 **Multi-Theme** | Emoji prefixes for more engaging commit history |
| 🔧 **Configurable** | Support multiple AI providers and custom API endpoints |
| 🖥️ **Interactive** | Beautiful TUI with confirmation, editing, and regeneration |
| 🌍 **Multi-Language** | Support for Chinese and English output |

---

### 🚀 Quick Start

#### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/gitmind-cli.git
cd gitmind-cli

# Run install script
chmod +x install.sh
./install.sh
```

#### Configuration

```bash
# Run setup wizard
gitmind --setup
```

#### Usage

```bash
# Stage changes
git add .

# Generate commit message (interactive)
gitmind

# Auto-commit
gitmind -a

# Add context for better results
gitmind -m "Fixed login authentication bug"
```

---

### 📖 Usage Guide

#### Command Options

```bash
gitmind [options]

Options:
  -h, --help            Show help message
  -a, --auto            Auto commit without confirmation
  -m, --message TEXT    Add context message
  --setup               Run setup wizard
  --config              Show current configuration
  --types               Show commit types reference
  -v, --version         Show version
```

#### Environment Variables

```bash
# OpenAI
export OPENAI_API_KEY="sk-xxxxxxxx"

# Anthropic Claude
export ANTHROPIC_API_KEY="sk-ant-xxxxxxxx"

# Google Gemini
export GEMINI_API_KEY="xxxxxxxx"

# DeepSeek
export DEEPSEEK_API_KEY="sk-xxxxxxxx"
```

---

### 📦 Build & Deploy

```bash
# Install build tools
pip install build twine

# Build package
python -m build

# Publish to PyPI
python -m twine upload dist/*
```

---

### 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ by GitMind Team**

⭐ Star this repo if you find it helpful!

</div>

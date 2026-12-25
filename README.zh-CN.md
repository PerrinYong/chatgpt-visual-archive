# ChatGPT Visual Archive · ChatGPT 图文归档

[English](README.md) | 简体中文

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-6E56CF)](skills/chatgpt-visual-archive/SKILL.md)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](requirements.txt)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/PerrinYong/chatgpt-visual-archive?style=social)](https://github.com/PerrinYong/chatgpt-visual-archive/stargazers)

把 ChatGPT 对话归档到 Obsidian 或普通 Markdown 时，保留图解的布局、颜色和连线，同时让图中文字可搜索、可复制。

这是给 Agent 使用的 Skill。Agent 负责提取对话、核对图文、写入笔记；Python 脚本只负责发现和截取公开分享页上的可视元素，不直接生成完整笔记。

> **平时会把 AI 对话整理进 Obsidian 或 Markdown 笔记库？** 不妨先点亮右上角 ⭐ **[Star 收藏本仓库](https://github.com/PerrinYong/chatgpt-visual-archive)**，下次遇到带卡片、流程图或可视化组件的对话归档时即可直接调用。

## 使用

在已安装该 Skill 的 Codex（或 Claude Code / OpenCode）会话中输入：

> 用 `$chatgpt-visual-archive` 把这个 ChatGPT 分享链接的完整问答保存到指定笔记，保留原图和可折叠的图中文字。

截图脚本使用 Python 3.10+、Playwright 和本机 Chrome。安装 Python 依赖后可单独列出候选或截图：

```powershell
python -m pip install -r requirements.txt
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "<公开分享链接>"
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "<公开分享链接>" --out captures
```

可选 `--browser msedge` 或 `--browser chromium`（需备好对应浏览器）。脚本不读取登录凭据，也不创建分享链接。私人对话只在获授权的可见窗口或用户提供的截图中处理。候选识别依赖页面结构，需复核漏图、遮挡与裁切；交互图只保留截图时的状态。

## 安装与维护

[skills/chatgpt-visual-archive](skills/chatgpt-visual-archive/SKILL.md) 是唯一维护源。将该子目录复制到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`，或 Claude Code 的 `~/.claude/skills/`、OpenCode 的 `.opencode/skills/`），无需复制整个仓库。修改源码后先运行离线测试，再比对安装目录，确认没有独立修改后同步。已安装的副本不会自动更新。

```powershell
python -X utf8 -m unittest discover -s tests -v
```

测试使用本地模拟页面和临时目录，无需 ChatGPT 账号。不要将真实对话、截图或浏览器数据提交到项目。

## 关联开源工具与支持

- **[PerrinYong/jops-for-jenkins](https://github.com/PerrinYong/jops-for-jenkins)**：面向 AI Agent 的 Jenkins CI/CD 工程 Skill 与零依赖 Go CLI `jops`（[设计文章刊载于 `jenkins.io/blog` 官方博客](https://www.jenkins.io/blog/2026/12/23/why-ai-agents-still-need-jenkins/)）。
- **[PerrinYong/profile-craft](https://github.com/PerrinYong/profile-craft)**：证据驱动的 GitHub Profile README 设计 Skill 与 Playwright 四态渲染审计工具。
- **[CrewBeeLab/CrewBee](https://github.com/CrewBeeLab/CrewBee)**：可复用的多 Agent Team 定义与独立审查系统。
- **[PerrinYong/awesome-cli-for-agents](https://github.com/PerrinYong/awesome-cli-for-agents)**：精选 87 个面向 AI Coding Agent 的低 Token 命令行工具、无头微引擎与输出压缩器（附[在线可筛选目录](https://perrinyong.github.io/awesome-cli-for-agents/)）。
- 如果本工具帮你保留了高质量的对话图解笔记，欢迎点个右上角 ⭐ **[GitHub Star](https://github.com/PerrinYong/chatgpt-visual-archive)** 支持更多笔记与 Agent 用户发现它。

## 开源协议

[MIT License](LICENSE)。

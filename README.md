# ChatGPT Visual Archive · ChatGPT 图文归档

把 ChatGPT 对话归档到 Obsidian 或普通 Markdown 时，保留图解的布局、颜色和连线，同时让图中文字可搜索、可复制。

这是给 Agent 使用的 Skill。Agent 负责提取对话、核对图文、写入笔记；Python 脚本只负责发现和截取公开分享页上的可视元素，不直接生成完整笔记。

## 使用

在已安装该 Skill 的 Codex 会话中输入：

> 用 $chatgpt-visual-archive 把这个 ChatGPT 分享链接的完整问答保存到指定笔记，保留原图和可折叠的图中文字。

截图脚本使用 Python 3.10+、Playwright 和本机 Chrome。安装 Python 依赖后可单独列出候选或截图：

```powershell
python -m pip install -r requirements.txt
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "<公开分享链接>"
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "<公开分享链接>" --out captures
```

可选 `--browser msedge` 或 `--browser chromium`（需备好对应浏览器）。脚本不读取登录凭据，也不创建分享链接。私人对话只在获授权的可见窗口或用户提供的截图中处理。候选识别依赖页面结构，需复核漏图、遮挡与裁切；交互图只保留截图时的状态。

## 安装与维护

[skills/chatgpt-visual-archive](skills/chatgpt-visual-archive/SKILL.md) 是唯一维护源。将该子目录复制到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`），无需复制整个仓库。修改源码后先运行离线测试，再比对安装目录，确认没有独立修改后同步。已安装的副本不会自动更新。

```powershell
python -X utf8 -m unittest discover -s tests -v
```

测试使用本地模拟页面和临时目录，无需 ChatGPT 账号。不要将真实对话、截图或浏览器数据提交到项目。

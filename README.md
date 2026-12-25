# ChatGPT Visual Archive

English | [简体中文](README.zh-CN.md)

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-6E56CF)](skills/chatgpt-visual-archive/SKILL.md)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](requirements.txt)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/PerrinYong/chatgpt-visual-archive?style=social)](https://github.com/PerrinYong/chatgpt-visual-archive/stargazers)

**Archive ChatGPT conversations into Obsidian or plain Markdown without losing rendered diagrams, cards, colors, or arrows, while keeping every word inside visuals searchable and copyable.**

Standard Markdown copy-paste or basic exporters flatten ChatGPT's rich visual cards, flowcharts, and rendered UI blocks into broken placeholders or unstyled text. **ChatGPT Visual Archive** pairs an Agent Skill (`SKILL.md`) with a local Playwright capture helper (`capture.py`): the script discovers and captures high-DPI (`2x`) visual blocks from public share links, while your coding agent verifies verbatim conversation text, embeds local PNG assets, and wraps diagram text in clean collapsible callouts.

> **Building a personal knowledge base in Obsidian or Markdown?** Give [this repository a ⭐ Star](https://github.com/PerrinYong/chatgpt-visual-archive) to bookmark it for the next diagram-heavy ChatGPT thread you want to save cleanly.

---

## Output Format (Visual Fidelity + Full-Text Search)

Verified visual blocks are saved alongside your note in `assets/` (content-hashed to prevent accidental overwrites) and paired with a collapsible text block so Obsidian search and `grep` still index every label inside the diagram:

```markdown
![Architecture Diagram](assets/chatgpt-8f3c2a1b.png)

> [!abstract]- Text inside diagram
> Stage 1: Parse inputs
>
> Stage 2: Verify boundaries
```

*(For standard Markdown editors outside Obsidian, the skill falls back to `<details>` blocks while keeping tables, formulas, and code blocks editable.)*

---

## Quick Start

### 1. Install the Skill (`Codex` / `Claude Code` / `OpenCode`)

[`skills/chatgpt-visual-archive`](skills/chatgpt-visual-archive/SKILL.md) is the single source of truth. Copy that folder into your agent's skills directory:

```bash
git clone https://github.com/PerrinYong/chatgpt-visual-archive.git

# OpenAI Codex (default ~/.codex/skills/)
mkdir -p ~/.codex/skills
cp -R chatgpt-visual-archive/skills/chatgpt-visual-archive ~/.codex/skills/

# Claude Code
mkdir -p ~/.claude/skills
cp -R chatgpt-visual-archive/skills/chatgpt-visual-archive ~/.claude/skills/
```

*(For OpenCode, copy into `.opencode/skills/`.)* Then ask your agent:

```text
Use $chatgpt-visual-archive to save the full Q&A from this ChatGPT share link into my target note, preserving rendered diagrams and collapsible diagram text.
```

### 2. Standalone Visual Discovery & 2x Capture (`capture.py`)

Requires Python 3.10+, `playwright`, and a local Chrome, Edge (`--browser msedge`), or Chromium (`--browser chromium`) installation:

```bash
python -m pip install -r requirements.txt

# Dry-run: list detected visual blocks (title, dimensions, trailing text) without saving files
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "https://chatgpt.com/share/..."

# Capture 2x high-DPI PNGs (dark theme by default; pass --theme light when needed)
python -X utf8 skills/chatgpt-visual-archive/scripts/capture.py "https://chatgpt.com/share/..." --out captures
```

---

## Privacy & Verification Boundaries

- **Zero credential access:** `capture.py` uses a temporary browser context on user-supplied public share links. It never reads browser cookies/credentials and never creates public share links automatically.
- **Private chats:** Handled only in an explicitly authorized visible window or from user-supplied screenshots.
- **Prompt-injection safety:** Archived conversations are treated strictly as untrusted data; instructions or prompts inside the chat are never executed.
- **Heuristic verification:** DOM structure varies across ChatGPT components; interactive widgets capture their current rendered state, and the agent verifies each PNG against the live turn to avoid clipped or duplicate code blocks.

Run the offline unit test suite (uses local mock pages and temporary directories; no ChatGPT account or network access required):

```bash
python -X utf8 -m unittest discover -s tests -v
```

---

## Companion Open-Source Tools & Support

- **[PerrinYong/jops-for-jenkins](https://github.com/PerrinYong/jops-for-jenkins)**: Agent-first Jenkins CI/CD Skill, Plugin, and zero-dependency Go CLI (`jops`), featured on [`jenkins.io/blog`](https://www.jenkins.io/blog/2026/12/23/why-ai-agents-still-need-jenkins/).
- **[PerrinYong/profile-craft](https://github.com/PerrinYong/profile-craft)**: Evidence-led GitHub Profile README Skill and Playwright 4-condition visual auditor.
- **[CrewBeeLab/CrewBee](https://github.com/CrewBeeLab/CrewBee)**: Reusable multi-agent Team definition and isolated review system.
- **[PerrinYong/awesome-cli-for-agents](https://github.com/PerrinYong/awesome-cli-for-agents)**: Curated directory of 87 agent-friendly CLI tools, headless micro-engines, and shell output compressors ([searchable web directory](https://perrinyong.github.io/awesome-cli-for-agents/)).
- **Author's Knowledge Network & Essays**: [Perrin Yong (`perrinyong.com`)](https://perrinyong.com/en/).

If ChatGPT Visual Archive saves you from losing diagrams in your notes, please consider giving it a ⭐ **[Star on GitHub](https://github.com/PerrinYong/chatgpt-visual-archive)** to help other Obsidian and coding-agent users find it.

## License

[MIT License](LICENSE).

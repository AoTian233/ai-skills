<div align="center">

[中文](./README.md) · **English**

# 🧰 AoTian233 AI Skills

#### A curated collection of custom AI Agent Skills built for real-world workflows

[![Skills](https://img.shields.io/badge/Skills-1-10B981?style=for-the-badge)](#-skills)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-8B5CF6?style=for-the-badge)](https://agentskills.io)
[![Validate](https://img.shields.io/github/actions/workflow/status/AoTian233/ai-skills/validate.yml?style=for-the-badge&label=Validate)](./.github/workflows/validate.yml)

![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-D97706?style=flat-square&logo=anthropic&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-Skill-10B981?style=flat-square&logo=openai&logoColor=white)
![Antigravity](https://img.shields.io/badge/Antigravity-Skill-3B82F6?style=flat-square)
![40+ Agents](https://img.shields.io/badge/40%2B_Agents-Compatible-6366F1?style=flat-square)

</div>

This repository hosts self-made AI Agent Skills refined through real projects and daily workflows.

Each skill follows the open [Agent Skills](https://agentskills.io) specification (`SKILL.md`) and works across **Claude Code, Codex, Antigravity, Cursor**, and 40+ compatible agents.

---

## 📋 Index

| Skill | Summary | Docs |
|---|---|---|
| 📊 [**ai-ppt**](#-ai-ppt-end-to-end-presentation-decks) | End-to-end presentation deck builder: web research & fact ledger → slide copy + speaker notes → 2-slide style gate → full-page AI rendering + contact sheet QA → offline `.pptx` assembly | [SKILL.md](./skills/ai-ppt/SKILL.md) |

---

## 📦 Installation

### Option 1: Install via `skills` CLI (Recommended)

```bash
# List available skills
npx skills add AoTian233/ai-skills --list

# Install all or a specific skill
npx skills add AoTian233/ai-skills
npx skills add AoTian233/ai-skills --skill ai-ppt
```

### Option 2: Ask Your Agent Directly

In Claude Code, Codex, or Antigravity:

```text
Please install this skill: https://github.com/AoTian233/ai-skills/tree/main/skills/ai-ppt
```

> Keep the full skill directory (`scripts/`, `references/`, `assets/`), not just `SKILL.md`.

### Option 3: Manual Copy

| Tool | Global (All Projects) | Project-scoped |
|---|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` | `.claude/skills/<skill-name>/` |
| Antigravity / Codex / Gemini CLI | `~/.agents/skills/<skill-name>/` | `.agents/skills/<skill-name>/` |

### Option 4: Plugin Marketplace (Claude Code / Codex)

In Claude Code:

```text
/plugin marketplace add AoTian233/ai-skills
/plugin install ai-skills@ai-skills
```

In Codex CLI:

```bash
codex plugin marketplace add AoTian233/ai-skills
codex plugin add ai-skills@ai-skills
```

---

## ✨ Skills

<a id="-skills"></a>

<table>
<tr><td>

### 📊 ai-ppt (End-to-End Presentation Decks)

> *"On-screen text rendered directly into full-page visuals, full speaker scripts in presenter notes, and every number traced to a verified source."*

Starting from a single topic (or rough idea), `ai-ppt` walks through research, script drafting, a 2-page visual style confirmation gate, full-page AI image generation, contact-sheet rhythm inspection, word-by-word verification, and offline `.pptx` packaging with presenter notes.

**Key Highlights**

- **Duration-driven pacing**: Derives slide count from presentation duration (~250 Chinese chars/min) with built-in buffer time.
- **Traceable fact ledger**: Cross-verifies key numbers across independent sources in `sources.md` before putting them on slides.
- **Two confirmation gates**: Confirms the full slide-by-slide script first, then generates only 2 sample slides (cover + densest slide) before rendering the full deck.
- **Automated assembly & QA**: Includes `doctor.py`, `contact_sheet.py`, `build_deck.py`, `prep_video.py`, and Windows Office COM `export_qa.ps1`.

<details>
<summary>📸 Sample Slides Preview (All 7 slides from <code>skills/ai-ppt/assets/example/</code>)</summary>

<table>
  <tr>
    <td colspan="2" align="center">
      <b>P01 · Cover</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p01.jpg" alt="P01 Cover" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P02 · Agenda</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p02.jpg" alt="P02 Agenda" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P03 · 01 Criterion</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p03.jpg" alt="P03 Criterion" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P04 · 02 Structure</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p04.jpg" alt="P04 Structure" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P05 · 03 Visuals</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p05.jpg" alt="P05 Visuals" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P06 · 04 Delivery</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p06.jpg" alt="P06 Delivery" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P07 · Summary</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p07.jpg" alt="P07 Summary" width="100%" />
    </td>
  </tr>
</table>

</details>

→ [SKILL.md](./skills/ai-ppt/SKILL.md)

</td></tr>
</table>

---

## 🛠️ Adding a New Skill

1. Copy [`templates/skill-template/`](./templates/skill-template/SKILL.md) to `skills/<skill-name>/`.
2. Fill out `SKILL.md` (with `name` and `description` YAML frontmatter) and any `scripts/`, `references/`, or `assets/`.
3. Update [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json), `README.md`, and `README.en.md`.
4. Ensure no secrets, tokens, or local private paths are committed; [Validate Skills](./.github/workflows/validate.yml) checks frontmatter and manifest integrity on push.

---

<div align="center">

Made by [@AoTian233](https://github.com/AoTian233)

</div>

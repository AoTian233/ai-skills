<div align="center">

**中文** · [English](./README.en.md)

# 🧰 AoTian233 AI Skills

#### 自己打磨并长期在用的 AI Agent Skills 合集

[![Skills](https://img.shields.io/badge/Skills-1-10B981?style=for-the-badge)](#-skills)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-8B5CF6?style=for-the-badge)](https://agentskills.io)
[![Validate](https://img.shields.io/github/actions/workflow/status/AoTian233/ai-skills/validate.yml?style=for-the-badge&label=Validate)](./.github/workflows/validate.yml)

![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-D97706?style=flat-square&logo=anthropic&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-Skill-10B981?style=flat-square&logo=openai&logoColor=white)
![Antigravity](https://img.shields.io/badge/Antigravity-Skill-3B82F6?style=flat-square)
![40+ Agents](https://img.shields.io/badge/40%2B_Agents-Compatible-6366F1?style=flat-square)

</div>

这里收录的是我在真实项目与日常工作流中打磨出来的自制 AI Skills。

每个 Skill 都是一套可被 Agent 直接加载的结构化指令与配套脚本，遵循 [Agent Skills](https://agentskills.io) 开放标准，兼容 **Claude Code、Codex、Antigravity、Cursor** 等 40+ 支持 `SKILL.md` 规范的 Agent。

---

## 📋 目录

| Skill | 一句话说明 | 文档 |
|---|---|---|
| 📊 [**ai-ppt（汇报 PPT 端到端生成）**](#-ai-ppt汇报-ppt-端到端生成) | 从主题出发：联网检索建事实台账 → 写逐页上屏字与口播稿 → 2 张样张确认 → 整页 AI 生图＋拼总览图自检 → 组装带演讲者备注的离线 `.pptx` | [SKILL.md](./skills/ai-ppt/SKILL.md) |

---

## 📦 安装方式

### 方式一：通过 `skills` CLI 一键安装（推荐）

```bash
# 查看仓库内可用的 Skills
npx skills add AoTian233/ai-skills --list

# 安装全部或指定 Skill
npx skills add AoTian233/ai-skills
npx skills add AoTian233/ai-skills --skill ai-ppt
```

### 方式二：直接让 Agent 安装

在 Claude Code、Codex、Antigravity 等工具里，直接发送：

```text
帮我安装这个 skill：https://github.com/AoTian233/ai-skills/tree/main/skills/ai-ppt
```

> 安装时请保留完整的 Skill 目录（包含 `scripts/`、`references/`、`assets/`），仅复制 `SKILL.md` 会缺少环境自检、拼总览图与 `.pptx` 组装脚本。

### 方式三：手动复制到本地 Skills 目录

| 工具 | 全局可用（所有项目） | 仅当前项目可用 |
|---|---|---|
| Claude Code | `~/.claude/skills/<skill-name>/` | `.claude/skills/<skill-name>/` |
| Antigravity / Codex / Gemini CLI 等 | `~/.agents/skills/<skill-name>/` | `.agents/skills/<skill-name>/` |

### 方式四：作为插件市场订阅（Claude Code / Codex）

Claude Code 中输入：

```text
/plugin marketplace add AoTian233/ai-skills
/plugin install ai-skills@ai-skills
```

Codex 终端运行：

```bash
codex plugin marketplace add AoTian233/ai-skills
codex plugin add ai-skills@ai-skills
```

---

## ✨ Skills

<a id="-skills"></a>

<table>
<tr><td>

### 📊 ai-ppt（汇报 PPT 端到端生成）

> *"文字画进整页视觉图，口播放进演讲者备注，事实追到可核验的台账里。"*

从**一个主题**（甚至只有大致方向）出发，端到端产出一份可以直接上台讲的离线 `.pptx` 汇报演示文稿：先检索资料建立事实台账，再写逐页上屏短句与口播词，接着只出 **2 张风格样张**确认视觉基调，最后全量整页 AI 生图、拼缩略图总览查节奏、逐页核对文字并打包成 `.pptx`。

**核心流程（两道确认门防返工）**

1. **0 · 定位与倒推页数**：根据汇报场合与发言时长（约 250 字/分钟）倒推合理页数，不死板套模板。
2. **1 · 联网检索与事实台账**：关键数字要求独立来源互证，落盘 `sources.md`，无来源数字不上屏。
3. **2 · 逐页文字稿（确认门 1）**：每页拆分为【上屏文字】短句 +【口播词】完整段落 +【动作】提示，附时长分配表，用户确认后才进出图。
4. **3–4 · 定风格与 2 张样张（确认门 2）**：只先画封面 + 内容最复杂的一页，暴露中文渲染与排版风险，点头后再全量生图。
5. **5–6 · 全量生图、总览图与逐字核对**：生成 16:9 高清页面图，运行 `contact_sheet.py` 拼出整套总览图查版式节奏，并逐页 Read 校对文字笔误。
6. **7 · 组装与 QA 交付**：`build_deck.py` 将图片与口播备注打包为 `.pptx`（可选嵌入瘦身视频），Windows 下可通过 `export_qa.ps1` 调用 Office COM 导出逐页图验收。

**适合场景**

- 课堂展示、学术答辩、项目汇报、方案路演等需要"高视觉质感 + 配套讲稿"的演示
- 已经有粗略讲稿或资料，想整理成带演讲者备注的成片 `.pptx`
- 对整页生图型 PPT 进行单页改字、换风格或定点返工

**不适合场景**

- 需要交付后期可在 PowerPoint 里逐个文本框手动微调的原生矢量文字稿
- 飞书在线幻灯片（Lark Slides）的常规文档编辑

**怎么触发**

```text
帮我做一个 8 分钟的课堂汇报 PPT，主题是……
用 ai-ppt 把这份演讲稿做成带备注的汇报 PPT
我准备做个项目答辩 PPT，先帮我查资料写大纲
（或直接把 ai-ppt Skill 交给 Agent，由它主动引导开场）
```

<details>
<summary>📸 样例成片效果预览（完整 7 页，节选自 <code>skills/ai-ppt/assets/example/</code>：《一个好的PPT，包含哪些因素？》）</summary>

<table>
  <tr>
    <td colspan="2" align="center">
      <b>P01 · 封面</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p01.jpg" alt="P01 封面" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P02 · 目录（四件事）</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p02.jpg" alt="P02 目录" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P03 · 01 判断标准</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p03.jpg" alt="P03 判断标准" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P04 · 02 结构</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p04.jpg" alt="P04 结构" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P05 · 03 视觉</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p05.jpg" alt="P05 视觉" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <b>P06 · 04 讲述</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p06.jpg" alt="P06 讲述" width="100%" />
    </td>
    <td width="50%" align="center">
      <b>P07 · 结语</b><br />
      <img src="./skills/ai-ppt/assets/example/pages/p07.jpg" alt="P07 结语" width="100%" />
    </td>
  </tr>
</table>

</details>

**配套脚本与目录**

- `scripts/doctor.py`：一键检查 `python-pptx`、`Pillow`、`imageio-ffmpeg` 与本机 Office COM 环境
- `scripts/contact_sheet.py`：把整套页面图拼成总览图，检查节奏与视觉撞脸
- `scripts/build_deck.py`：由 `manifest.json` 组装带演讲者备注的离线 `.pptx`
- `scripts/export_qa.ps1` / `scripts/prep_video.py`：Windows 导出质检与本地嵌入视频瘦身抽帧

→ [SKILL.md](./skills/ai-ppt/SKILL.md) · [检索与大纲规范](./skills/ai-ppt/references/research-and-outline.md) · [生图规范](./skills/ai-ppt/references/page-image-generation.md) · [组装与质检](./skills/ai-ppt/references/assembly-and-qa.md)

</td></tr>
</table>

---

## 🛠️ 新增与维护 Skill

仓库提供了开箱即用的起始模板：

1. 将 [`templates/skill-template/`](./templates/skill-template/SKILL.md) 复制到 `skills/<skill-name>/`。
2. 编写 `SKILL.md`（保留标准 YAML `name` 与 `description` frontmatter）以及配套的 `scripts/`、`references/`、`assets/`。
3. 同步更新 [`.claude-plugin/marketplace.json`](./.claude-plugin/marketplace.json)、`README.md` 与 `README.en.md`。
4. 推送前确认不包含本地密钥、Token 或个人隐私路径；仓库配置的 [Validate Skills](./.github/workflows/validate.yml) 会自动校验结构与清单一致性。

---

## 🌟 关于

这里存放我自己打磨、实际高频使用的 AI Agent Skills。如果某个 Skill 对你有帮助，欢迎点个 ⭐ Star；有建议或遇到问题，也欢迎在 Issues 中交流。

<div align="center">

Made by [@AoTian233](https://github.com/AoTian233)

</div>

<p align="center">
  <img src="assets/banner.jpg" alt="Grok Marketing Skills" width="100%">
</p>

<h1 align="center">Grok Marketing Skills</h1>

<p align="center">
  <b>Direct Response • Carousel • Hooks • Viral • Funnel</b><br>
  Production-grade marketing skills for <b>Grok</b>, <b>Grok Build</b> and <b>Grok Bot</b> — in English and Brazilian Portuguese.
</p>

<p align="center">
  <a href="https://github.com/cliquixcode/grok-marketing-skills/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/cliquixcode/grok-marketing-skills/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="skills" src="https://img.shields.io/badge/skills-9%20%C3%97%202%20languages-1f6feb">
  <img alt="Grok Build" src="https://img.shields.io/badge/Grok%20Build-ready-111827">
  <img alt="Grok Bot" src="https://img.shields.io/badge/Grok%20Bot-ready-111827">
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/license-MIT-6b7280"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.pt-BR.md">Português (Brasil)</a>
</p>

---

## Overview

A library of **skills** — standardized, testable instruction sets that turn Grok into a specialist for each marketing deliverable: direct response copy, full funnels, video ads, short-form scripts, carousels, viral modeling and character-driven video.

Every skill defines **when to use it, inputs, process, output format, rules and a quality checklist**, so results are consistent and guarded against invented data and non-compliant claims.

## Install

### Grok Build

```bash
# macOS / Linux / WSL — English skills, available in every project
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang en
```

```powershell
# Windows PowerShell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Lang en
```

Open `grok` in any project and type `/` — e.g. `/ad-hook-stacking`, `/anti-slop-carousel`.
Project-only install, updates and uninstall: [`docs/en/grok-build.md`](docs/en/grok-build.md).

### Grok Bot

```bash
# macOS / Linux / WSL
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target grok-bot --lang en
```

```powershell
# Windows PowerShell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Target grok-bot -Lang en
```

Add your `XAI_API_KEY` to `~/.grok-marketing-skills/bot/.env`, then:

```bash
grok-marketing --list
grok-marketing --skill persuasive-script-5 "Topic: meal-prep boxes. Audience: office workers. 30s."
grok-marketing --auto "10 hooks for an English course ad"
```

Library usage (Telegram, WhatsApp, Discord, n8n): [`docs/en/grok-bot.md`](docs/en/grok-bot.md).

### Both at once

```bash
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target all --lang en
```

> Use `--lang pt-BR` for the Portuguese edition. Re-running the installer with another language swaps the set cleanly.

### Grok (chat)

Paste a `SKILL.md` into the conversation followed by your briefing — see [`docs/en/grok.md`](docs/en/grok.md).

## Skills

| Skill (en) | Skill (pt-BR) | What it does | Priority |
|---|---|---|---|
| [`anti-slop-carousel`](skills/en/anti-slop-carousel/SKILL.md) | [`anti-slop-carrossel`](skills/pt-BR/anti-slop-carrossel/SKILL.md) | Strips AI "slop" from carousels and short copy, with a slop score | High |
| [`copy-master-blaster`](skills/en/copy-master-blaster/SKILL.md) | [`copy-master-blaster`](skills/pt-BR/copy-master-blaster/SKILL.md) | Direct response copy (Caples, Halbert, Makepeace): big idea, headlines, lead, offer | High |
| [`senior-funnel-copy`](skills/en/senior-funnel-copy/SKILL.md) | [`copy-senior-funil`](skills/pt-BR/copy-senior-funil/SKILL.md) | Full funnel: ad, sales page, checkout, order bump, upsell, thank-you | High |
| [`ad-hook-stacking`](skills/en/ad-hook-stacking/SKILL.md) | [`empilhamento-gancho-anuncios`](skills/pt-BR/empilhamento-gancho-anuncios/SKILL.md) | Stacked hooks (visual + text + spoken) with a test matrix for hook rate | High |
| [`persuasive-script-5`](skills/en/persuasive-script-5/SKILL.md) | [`roteiro-persuasivo-5`](skills/pt-BR/roteiro-persuasivo-5/SKILL.md) | 5-step short video script: Hook → Identification → Shift → Proof → CTA | High |
| [`viral-content-modeler`](skills/en/viral-content-modeler/SKILL.md) | [`viral-content-modeler`](skills/pt-BR/viral-content-modeler/SKILL.md) | Forensic modeling of viral posts: extract the skeleton, rebuild without copying | High |
| [`avatar-authority-scene-engine`](skills/en/avatar-authority-scene-engine/SKILL.md) | [`avatar-authority-scene-engine`](skills/pt-BR/avatar-authority-scene-engine/SKILL.md) | Authority avatar scenes with a visual bible and consistent prompts | Medium |
| [`health-recipe-hook-flow`](skills/en/health-recipe-hook-flow/SKILL.md) | [`saude-receita-hook-flow`](skills/pt-BR/saude-receita-hook-flow/SKILL.md) | Scene flows for health and recipe videos, with compliance guardrails | Medium |
| [`vo-luiza-video-director`](skills/en/vo-luiza-video-director/SKILL.md) | [`vo-luiza-video-director`](skills/pt-BR/vo-luiza-video-director/SKILL.md) | Vó Luiza series direction: character bible, script, scene prompts | Medium |

## Recommended workflows

| Goal | Skill chain (en) |
|---|---|
| Carousel from scratch | `viral-content-modeler` → `anti-slop-carousel` |
| Video ad | `copy-master-blaster` → `ad-hook-stacking` |
| Full funnel | `copy-master-blaster` → `senior-funnel-copy` |
| Expert video | `persuasive-script-5` → `avatar-authority-scene-engine` |
| Vó Luiza episode | `health-recipe-hook-flow` → `vo-luiza-video-director` |

## Repository layout

```
grok-marketing-skills/
├── skills/
│   ├── en/<skill>/              SKILL.md + references/ + examples/
│   └── pt-BR/<skill>/           SKILL.md + references/ + examples/
├── bot/                         Grok Bot (CLI + library, stdlib only)
├── install.sh · install.ps1     one-line installers for Grok Build and Grok Bot
├── scripts/validate_skills.py   validation + catalog generation
├── tests/                       unit and end-to-end tests
├── templates/                   new-skill templates (en, pt-BR)
├── docs/{en,pt-BR}/             guides and architecture
└── catalog.json                 generated skill index
```

Skill contract, versioning and the quality pipeline: [`docs/en/architecture.md`](docs/en/architecture.md).

## Development

```bash
make help      # list targets
make check     # validation + stale-catalog check + tests
make catalog   # regenerate catalog.json after editing a skill
```

CI runs validation and tests on Python 3.10 and 3.13, shellcheck on the installer and the Windows installer end to end.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). Security reports: [`SECURITY.md`](SECURITY.md).

## License

[MIT](LICENSE) © cliquixcode

---

<p align="center"><sub>cliquixcode • Built with Grok</sub></p>

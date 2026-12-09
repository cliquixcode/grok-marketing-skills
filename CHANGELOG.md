# Changelog

All notable changes to this project are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this project follows [Semantic Versioning](https://semver.org/).

## [2.1.0] — 2026-12-09

### Added

- `ugc-ad-scripts` / `roteiros-ugc` — UGC scripts (testimonial, unboxing, problem-solution, routine, comparison) with talking points, shot list, hook variations and disclosure rules.
- `ugc-creator-brief` / `briefing-criador-ugc` — creator brief with deliverables, technical specs, timeline, usage rights and approval criteria.
- `email-whatsapp-sequences` / `sequencias-email-whatsapp` — welcome, launch, abandoned cart, unpaid order, post-purchase and win-back sequences.

### Removed

- Three video-production skills, in both languages, replaced by the UGC and lifecycle skills above.

## [2.0.0] — 2026-12-09

### Added

- English edition of all 9 skills under `skills/en/`, written natively for an English-speaking audience.
- Grok Build support: frontmatter fields `argument-hint` and `metadata` (author, short description); every skill works as a `/command`.
- One-line installers: `install.sh` (macOS/Linux/WSL) and `install.ps1` (Windows) for Grok Build and Grok Bot, with user/project scope, language switch, symlink mode and safe uninstall via manifest.
- `grok-marketing` launcher for Grok Bot.
- Grok Bot `--lang` option, `GROK_SKILLS_LANG` setting and language-aware routing.
- Bilingual parity check (`translation` field, validated both ways).
- Test suite (`tests/`): library structure, catalog freshness, frontmatter parser, routing in both languages, installer end to end.
- CI: Python 3.10 and 3.13 matrix, shellcheck, Windows installer job.
- `Makefile`, `SECURITY.md`, English and Portuguese docs and templates.

### Changed

- **Breaking:** skills moved from `skills/<name>/` to `skills/<language>/<name>/`.
- `catalog.json` schema 2: adds `id`, `language` and `translation`.
- Grok Bot raises typed errors in library mode instead of exiting the process.
- `README.md` is now in English; Portuguese moved to `README.pt-BR.md`.

## [1.0.0] — 2026-12-09

### Added

- 9 marketing skills in pt-BR.
- Grok Bot CLI and library, skill validator, catalog, CI, docs.

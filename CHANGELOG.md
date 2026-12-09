# Changelog

All notable changes to this project are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this project follows [Semantic Versioning](https://semver.org/).

## [2.0.0] — 2026-12-09

### Added

- English edition of all 9 skills under `skills/en/`, written natively for an English-speaking audience.
- Grok Build support: frontmatter fields `argument-hint` and `metadata` (author, short description); every skill works as a `/command`.
- One-line installers: `install.sh` (macOS/Linux/WSL) and `install.ps1` (Windows) for Grok Build and Grok Bot, with user/project scope, language switch, symlink mode and safe uninstall via manifest.
- `grok-marketing` launcher for Grok Bot.
- Grok Bot `--lang` option, `GROK_SKILLS_LANG` setting and language-aware routing.
- Bilingual parity check (`translation` field, validated both ways).
- Test suite (`tests/`): library structure, catalog freshness, frontmatter parser, routing in both languages, installer end to end.
- CI: Python 3.9 and 3.12 matrix, shellcheck, Windows installer job.
- `Makefile`, `SECURITY.md`, English and Portuguese docs and templates.

### Changed

- **Breaking:** skills moved from `skills/<name>/` to `skills/<language>/<name>/`.
- `catalog.json` schema 2: adds `id`, `language` and `translation`.
- Grok Bot raises typed errors in library mode instead of exiting the process.
- `README.md` is now in English; Portuguese moved to `README.pt-BR.md`.

## [1.0.0] — 2026-12-09

### Added

- 9 marketing skills in pt-BR: `anti-slop-carrossel`, `copy-master-blaster`, `copy-senior-funil`, `empilhamento-gancho-anuncios`, `roteiro-persuasivo-5`, `viral-content-modeler`, `avatar-authority-scene-engine`, `saude-receita-hook-flow`, `vo-luiza-video-director`.
- Grok Bot CLI and library, skill validator, catalog, CI, docs.

[2.0.0]: https://github.com/cliquixcode/grok-marketing-skills/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/cliquixcode/grok-marketing-skills/releases/tag/v1.0.0

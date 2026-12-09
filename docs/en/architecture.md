# Architecture

## Principles

1. **One skill, one responsibility.** Each skill owns one type of deliverable. Larger workflows chain skills.
2. **A standard contract.** Every `SKILL.md` has the same frontmatter and the same sections, so people, Grok Build and Grok Bot all know where to find things.
3. **Progressive disclosure.** `SKILL.md` holds the essentials; long material lives in `references/` and samples in `examples/`, loaded only when needed.
4. **Single source of truth.** `catalog.json` is generated from the frontmatter and checked in CI. Nobody edits it by hand.
5. **Bilingual parity.** Every skill exists in `pt-BR` and `en`, linked through the `translation` field and checked both ways.
6. **Explicit guardrails.** Every skill states what it must not do (invent data, forbidden claims, fake credentials).

## Layout

```
grok-marketing-skills/
├── skills/
│   ├── pt-BR/<skill>/              SKILL.md + references/ + examples/
│   └── en/<skill>/                 SKILL.md + references/ + examples/
├── bot/grok_bot.py                 Grok Bot: CLI + library for the Grok API
├── install.sh / install.ps1        one-line installers (Grok Build, Grok Bot)
├── scripts/validate_skills.py      validation + catalog generation
├── tests/                          unit and end-to-end tests
├── templates/                      starting point for new skills (pt-BR, en)
├── docs/{en,pt-BR}/                guides
├── catalog.json                    generated skill index
└── .github/                        CI, issue and PR templates
```

## Skill contract

### Frontmatter

| Field | Type | Rule |
|---|---|---|
| `name` | string | kebab-case, equals the folder name; becomes the `/command` in Grok Build |
| `description` | string | One sentence, ≤ 300 chars: what it does and when to use it |
| `version` | semver | `MAJOR.MINOR.PATCH` |
| `language` | enum | `pt-BR` or `en`, equals the parent folder |
| `category` | string | e.g. `copywriting`, `content`, `ads`, `ugc`, `video` |
| `priority` | enum | `alta/media/baixa` (pt-BR) or `high/medium/low` (en) |
| `tags` | list | `[a, b, c]` — also used by Grok Bot routing |
| `compatible` | list | `[grok, grok-bot, grok-build]` |
| `argument-hint` | string | Autocomplete hint for the slash command in Grok Build |
| `translation` | string | Name of the equivalent skill in the other language |
| `metadata.author` | string | `cliquixcode` |
| `metadata.short-description` | string | Short label shown in Grok Build |

### Required sections

| pt-BR | en |
|---|---|
| Quando usar | When to use |
| Entradas | Inputs |
| Processo | Process |
| Formato de saída | Output format |
| Regras | Rules |
| Checklist de qualidade | Quality checklist |

A `References` / `Referências` section is required when the skill ships supporting files; every file cited in backticks must exist.

## Versioning

- **PATCH** — wording fix, new example.
- **MINOR** — new section, new reference, new backwards-compatible output variation.
- **MAJOR** — change to the output format or to required inputs.

Bump both languages together and log every change in `CHANGELOG.md`.

## Quality pipeline

```
edit skill → make catalog → make test → commit → CI (validation, stale catalog, tests on 3.10/3.13, shellcheck, Windows installer)
```

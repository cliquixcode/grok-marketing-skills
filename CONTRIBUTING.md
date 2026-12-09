# Contributing

> 🇧🇷 Contribuições em português são bem-vindas. Todo PR deve manter as duas versões (pt-BR e en) da skill em sincronia.

## Development setup

```bash
git clone https://github.com/cliquixcode/grok-marketing-skills.git
cd grok-marketing-skills
make help        # list targets
make check       # validation + stale catalog + tests
```

Requirements: Python 3.10+, bash, `make` (optional). No third-party packages.

## Adding a skill

1. Scaffold both languages from the templates:
   ```bash
   mkdir -p skills/pt-BR/minha-skill skills/en/my-skill
   cp templates/SKILL_TEMPLATE.pt-BR.md skills/pt-BR/minha-skill/SKILL.md
   cp templates/SKILL_TEMPLATE.en.md    skills/en/my-skill/SKILL.md
   ```
2. Fill in the frontmatter and every required section (see [`docs/en/architecture.md`](docs/en/architecture.md)).
3. Point the `translation` fields at each other.
4. Put long material in `references/` and samples in `examples/`, and cite them under **References / Referências**.
5. Regenerate the catalog and run the checks:
   ```bash
   make catalog && make test
   ```
6. Try it for real:
   ```bash
   ./install.sh --target grok-build --lang en --link     # then /my-skill inside grok
   python bot/grok_bot.py --lang en --skill my-skill "test briefing"
   ```
7. Update `CHANGELOG.md` and the skill tables in both READMEs.

## Changing a skill

- Bump `version` in **both** languages following semver (see the architecture doc).
- Run `make check` before committing.

## Writing standards

- Instructions in the imperative, short sentences.
- Every skill has guardrails: never invent data, testimonials, studies or credentials.
- Examples with made-up data must say so or use placeholders.
- English skills are written natively for an English-speaking audience, not translated word for word.

## Commits and pull requests

Conventional commits:

- `feat(ad-hook-stacking): add hook type for live demos`
- `fix(copy-senior-funil): correct short sales page block order`
- `docs: update Grok Build install guide`

PRs must pass CI. Fill in the PR template checklist.

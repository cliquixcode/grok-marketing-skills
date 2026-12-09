# Security Policy

## Reporting a vulnerability

Please **do not** open a public issue for security problems. Use GitHub's private vulnerability reporting on this repository (**Security → Report a vulnerability**). You will get an acknowledgement within 5 business days.

## Scope

- `install.sh`, `install.ps1` — anything that could write outside `~/.grok/skills`, `./.grok/skills`, `~/.grok-marketing-skills` or the launcher directory.
- `bot/grok_bot.py` — handling of `XAI_API_KEY` and outbound requests.
- Skills — instructions that could make the model produce deceptive claims, fake credentials or unsafe health guidance despite the guardrails.

## Good practices for users

- Read installer scripts before piping them to a shell: `curl -fsSL <url> -o install.sh && less install.sh && bash install.sh`.
- Keep `XAI_API_KEY` in `bot/.env` (git-ignored, mode `600`) or in a secret manager — never in code.

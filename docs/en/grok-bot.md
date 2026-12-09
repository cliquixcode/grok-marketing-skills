# Grok Bot (API)

`bot/grok_bot.py` loads any skill as the system prompt and calls the Grok API (xAI). It runs as a CLI (`grok-marketing`) or as a library inside your own bot. Standard library only — no `pip install`.

## One-line install

**macOS / Linux / WSL**

```bash
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target grok-bot --lang en
```

**Windows PowerShell**

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Target grok-bot -Lang en
```

Install into **both** Grok Build and Grok Bot: `--target all` (PowerShell: `-Target all`).

The installer:

1. clones the repository to `~/.grok-marketing-skills`;
2. creates `bot/.env` from `bot/.env.example` (permissions `600`);
3. installs the `grok-marketing` launcher in `~/.local/bin` (Windows: `~/.grok-marketing-skills/bin`).

Then add your key:

```bash
$EDITOR ~/.grok-marketing-skills/bot/.env    # XAI_API_KEY=...
```

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | — | API key from the xAI console (required) |
| `GROK_MODEL` | `grok-4.7` | Model id; see docs.x.ai for the current list |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | Chat completions endpoint |
| `GROK_SKILLS_LANG` | `pt-BR` | Default skill language (`pt-BR` or `en`) |

## CLI

```bash
grok-marketing --list
grok-marketing --lang en --skill persuasive-script-5 "Topic: meal-prep boxes. Audience: office workers. 30s."
grok-marketing --lang en --skill anti-slop-carousel --file my-carousel.txt
grok-marketing --lang en --auto "10 hooks for an English course ad"
grok-marketing --lang en --skill copy-master-blaster --interactive
grok-marketing --skill senior-funnel-copy --dry-run "test"     # no API call
```

## As a library (Telegram, WhatsApp, Discord, n8n, backend)

```python
import sys
sys.path.insert(0, "/path/to/grok-marketing-skills/bot")
from grok_bot import run_skill, route

# explicit skill
text = run_skill("ad-hook-stacking", "Product: Excel course, $97. Audience: office workers.", lang="en")

# automatic routing from the user's message
skill = route(user_message, lang="en")
text = run_skill(skill["name"], user_message, lang="en")
```

### Recommended chat-bot command map

| Command | pt-BR skill | en skill |
|---|---|---|
| `/carousel` | `anti-slop-carrossel` | `anti-slop-carousel` |
| `/copy` | `copy-master-blaster` | `copy-master-blaster` |
| `/funnel` | `copy-senior-funil` | `senior-funnel-copy` |
| `/hooks` | `empilhamento-gancho-anuncios` | `ad-hook-stacking` |
| `/script` | `roteiro-persuasivo-5` | `persuasive-script-5` |
| `/viral` | `viral-content-modeler` | `viral-content-modeler` |
| `/avatar` | `avatar-authority-scene-engine` | `avatar-authority-scene-engine` |
| `/recipe` | `saude-receita-hook-flow` | `health-recipe-hook-flow` |
| `/voluiza` | `vo-luiza-video-director` | `vo-luiza-video-director` |

Messages without a command go through `route()`. Keep per-user history (`messages`) so users can iterate ("make hook 3 shorter"), and cap the history length to control cost.

## How the prompt is assembled

```
[Grok Bot base instructions, in the skill's language]
=== SKILL ===
[SKILL.md without frontmatter]
=== FILE: references/... ===
[content]
```

Use `--no-references` to save tokens when the supporting files aren't needed.

## Security

- `bot/.env` is git-ignored; never commit it.
- In production, keep the key in a secret manager and inject it as an environment variable.

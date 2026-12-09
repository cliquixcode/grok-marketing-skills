# Installing in Grok Build

[Grok Build](https://x.ai/cli) is xAI's coding agent and CLI. It loads skills from `SKILL.md` folders and exposes each one as a slash command (`/<skill-name>`). Every skill in this repository is written to that format.

## Requirements

- Grok Build installed (`grok` on your PATH):
  ```bash
  curl -fsSL https://x.ai/cli/install.sh | bash        # macOS / Linux / WSL
  irm https://x.ai/cli/install.ps1 | iex               # Windows PowerShell
  ```
- `git`

## One-line install

**macOS / Linux / WSL**

```bash
# Portuguese skills (default), available in every project
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash

# English skills
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang en
```

**Windows PowerShell**

```powershell
irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1 | iex

# English skills
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Lang en
```

## Where the skills go

| Scope | Flag | Folder | Visible in |
|---|---|---|---|
| User (default) | `--scope user` | `~/.grok/skills/` | Every project |
| Project | `--scope project` | `./.grok/skills/` | The current repository only |

```bash
# project scope, run from the root of your project
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --scope project --lang en
```

Commit `./.grok/skills/` if you want your whole team to get the skills.

## Using the skills

```bash
cd your-project
grok
```

Then type `/` to list skills, or call one directly:

```
/ad-hook-stacking Product: online Excel course, $97. Audience: office workers. Format: UGC, 30s.
/anti-slop-carousel <paste your carousel>
/senior-funnel-copy Offer: ... Funnel: ad → sales page → checkout → bump → upsell
```

Grok Build can also pick a skill on its own when your request matches the skill's description.

## Updating, switching language, uninstalling

```bash
# update to the latest version (re-run the installer)
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang en

# switch language: installs the new set and removes the previous one
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang pt-BR

# uninstall
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --uninstall
```

The installer tracks what it installed in `.grok-marketing-skills.manifest` and only ever touches those folders — your own skills are left alone.

## Manual install

```bash
git clone https://github.com/cliquixcode/grok-marketing-skills.git
mkdir -p ~/.grok/skills
cp -R grok-marketing-skills/skills/en/* ~/.grok/skills/       # or skills/pt-BR/*
```

Developer option — symlink instead of copy, so `git pull` updates the skills in place:

```bash
./install.sh --target grok-build --lang en --link
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| Skill doesn't show up under `/` | Restart `grok`; confirm `~/.grok/skills/<name>/SKILL.md` exists |
| Skipped "already exists" warning | A folder with the same name exists and wasn't installed by this tool. Rename or remove it, then re-run |
| Project skills not found | Run `grok` inside the repository that contains `.grok/skills/` |

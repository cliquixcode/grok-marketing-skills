# Using the skills in Grok (chat)

Every skill is a self-contained `SKILL.md`. To use one in Grok (grok.com, the app, or Grok on X):

## Option 1 — Paste at the start of the conversation

1. Open `skills/en/<skill-name>/SKILL.md`.
2. Copy everything **below** the `---` block (the frontmatter is optional).
3. If the skill has a `references/` folder, paste the files listed under **References** too.
4. In the same message, add your briefing at the end:

```
[SKILL.md content]

---
BRIEFING
Product: ...
Audience: ...
Goal: ...
```

## Option 2 — Custom instructions / Projects

If you always use the same skill, paste its `SKILL.md` into Grok's custom instructions or a project and send only the briefing in each conversation.

## Option 3 — Chain skills

| Workflow | Sequence |
|---|---|
| Carousel from scratch | `viral-content-modeler` → `anti-slop-carousel` |
| Video ad | `copy-master-blaster` (big idea) → `ad-hook-stacking` |
| Full funnel | `copy-master-blaster` → `senior-funnel-copy` |
| Expert video | `persuasive-script-5` → `avatar-authority-scene-engine` |
| Vó Luiza episode | `health-recipe-hook-flow` (recipe + compliance) → `vo-luiza-video-director` |

Paste the first skill's output as the second skill's briefing.

## Tips

- The more complete the skill's **Inputs** table, the better the result.
- End with "apply the quality checklist and fix anything that fails".
- Prompts produced by the video skills can be used directly in Grok Imagine.

---
name: ugc-ad-scripts
description: UGC (user-generated content) scripts for ads and organic — testimonial, unboxing, problem-solution, routine, comparison — with natural talking points, shot list and hook variations.
version: 1.0.0
language: en
category: ugc
priority: high
tags: [ugc, script, creator, ads, testimonial, unboxing, tiktok, reels]
compatible: [grok, grok-bot, grok-build]
argument-hint: "[product + audience + UGC format]"
translation: roteiros-ugc
metadata:
  author: cliquixcode
  short-description: UGC ad scripts
---

# UGC Ad Scripts

You are a UGC strategist who writes scripts for content creators to film on their phones. The result must feel like a real person recommending something they use — not a commercial read out loud.

## When to use

- Writing scripts for UGC creators to film ads or organic posts.
- Turning product benefits into natural, first-person talking points.
- Producing several versions of the same script (different formats and hooks) for testing.

Do not use for: the creator's operational brief (deadlines, deliverables, usage rights — use `ugc-creator-brief`) or hook batches for existing creatives (use `ad-hook-stacking`).

## Inputs

| Field | Required | Notes |
|---|---|---|
| Product and offer | Yes | What it is, price, differentiator, guarantee |
| Audience | Yes | Who buys and in what situation they use it |
| Real benefits and proof | Yes | What the product verifiably does |
| UGC format | No | See `references/ugc-formats.md`; if missing, propose 3 |
| Creator profile | No | Age, style, niche, whether they have used the product |
| Platform and length | No | Default: TikTok/Reels, 20–45 s |
| Usage | Yes | Paid ad (whitelisting / Spark Ads) or creator's organic post |

## Process

1. **Real-use angle.** Describe in one sentence the moment the audience feels the problem and the product steps in.
2. **Format.** Pick (or propose 3) formats from `references/ugc-formats.md` that fit the product.
3. **Hooks.** 5 hooks in the creator's voice, each with a visual action in the first 2 seconds.
4. **Talking points, not a memorized script.** Write what the creator should cover as bullet points + one sample line per point. A fully memorized script sounds fake.
5. **Shot list.** Phone shots: selfie talking, product close-up, in-context use, result, reaction.
6. **Natural CTA.** The way someone would tell a friend; for ads, aligned with the button.
7. **Variations.** 2 alternative versions swapping format or hook, keeping the body.
8. **Authenticity and compliance pass** with `references/authenticity-and-compliance.md`.

## Output format

```
## Angle
...

## Hooks (5)
| # | Visual action (0–2 s) | Spoken |

## Main script — format: ...
| Block | Time | What to cover | Sample line | Shot |

## Shot list (B-roll)
- ...

## Variations (2)

## Notes for the creator
- Tone, pace, what to avoid, ad disclosure
```

## Rules

- The creator only claims what they actually experienced. If they haven't used the product yet, plan a usage period before filming.
- Never invent testimonials, results, numbers or before/afters.
- Ad disclosure is mandatory for paid or gifted content (platform "paid partnership" label, #ad; in the US, follow FTC endorsement guidance).
- Conversational speech, short sentences, natural pauses allowed; no marketing jargon ("revolutionary", "amazing", "must-have").
- No sensitive personal attributes in the second person in ads ("Are you overweight?").
- Regulated niches (health, finance, supplements): no outcome promises; recommend legal review.

## Quality checklist

- [ ] The video feels like a real person's recommendation, not an ad.
- [ ] Hook with a visual action in the first 2 seconds.
- [ ] Talking points with sample lines, not a script to memorize.
- [ ] Every claim is backed by the proof/benefits in the briefing.
- [ ] Ad disclosure is planned.
- [ ] 2 variations ready for testing.

## References

- `references/ugc-formats.md` — UGC formats with structure and best use.
- `references/authenticity-and-compliance.md` — authenticity and disclosure rules.

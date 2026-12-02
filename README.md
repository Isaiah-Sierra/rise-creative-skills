# Rise Creative Skills

A Claude skill that makes sermon-series key art: give it a series title and a sentence
about what it's about, and it returns 3-5 genuinely different graphic options, each in
a different visual style drawn from Rise Church's own past series art.

## What's inside

`plugins/rise-creative/skills/rise-series-art/`
- `SKILL.md`: the process (find the one idea, pick distinct styles, render, check).
- `references/lanes.md`: ten visual styles Rise has used, with examples and prompts.
- `references/taste-rules.md`: what works and what doesn't in Rise's series art.
- `library/`: past Rise series art as reference images with notes.
- `assets/`: the Rise logo.
- `examples/`: a full test run.

## Install

**Claude Code:**
```
/plugin marketplace add Isaiah-Sierra/rise-creative-skills
/plugin install rise-creative@rise-creative-skills
```

**Claude app (claude.ai / desktop):** Code > Download ZIP, unzip, then zip the folder
`plugins/rise-creative/skills/rise-series-art` and upload it under
Settings > Capabilities > Skills.

## Needs

The **Canva** connector turned on. Nothing else.

## Use

> Make 4 graphic options for "Whole": a three-week series on caring for your body,
> your soul and your time.

Artwork in `library/` belongs to Rise Church. Notes about other churches describe
design principles only and include none of their artwork.

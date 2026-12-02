---
name: rise-series-art
description: >-
  Makes 3-5 genuinely different key-art options for a Rise Church sermon series
  from just a title and a sentence about what it's about (or a full outline),
  grounded in Rise's own past series art instead of generic church-graphic
  taste. Each option is a different visual world, chosen against what Rise has
  liked and what it ran recently, and comes as a rendered 16:9 comp plus a card
  the team can react to. Use for "series graphic", "key art", "title graphic",
  "make some options for <series>", "graphic concepts", "what could <series>
  look like", "give us a few versions", or whenever rise-series-concepts needs art.
---

# Rise series art

The problem this fixes: asked to "be creative", Claude makes the same picture every
time (dark cinematic photo, centred serif, gold accent). Rise's own history is far
wider than that, and the team picks by reacting to options that are **different
enough to choose between**. So this skill does three things in order: find the one
idea, pick distinct worlds from Rise's own library, then render.

## What this needs

- **Canva connector** for the default route. Nothing else.
  The library images, lanes and tools all ship inside this skill folder.
- **Logo:** `assets/` holds the 2027 Rise logo (`RISE_disc_ink.svg` on light,
  `RISE_disc_white.svg` on dark, stacked lockups). In Canva, use the RISE Church brand
  kit logo if the account is on Rise's team; otherwise upload the file from `assets/`.
  Never redraw or AI-generate the logo.
- Other `rise-*` skills named below (`rise-canva-build`, `rise-creative-feedback`,
  `rise-series-kit`) are used if installed. Without them, do that step directly.

## Inputs

Ask once, in one message, only for what is missing:

| Field | Required | Notes |
|---|---|---|
| Series title | yes | exact spelling and case ("QUIET gODS" is a design decision) |
| What it's about | yes | one or two sentences is enough; an outline, passage or week titles is better |
| Weeks / dates | no | dated variant only if given |
| Audience | no | default whole church; youth or kids changes the lanes |
| Already decided | no | colours, an image, a must-have |
| How many | no | default 4; never fewer than 3 or more than 5 |

No sermon yet is normal: series are planned before they are written. Work from the
title and the description; do not ask for a manuscript.

## Step 1: find the one idea (before any visuals)

Write, in this order:
1. **The guest question.** What would someone who has never been to church feel or
   wonder about this topic? One line. ("Is God actually who I was told he is?")
2. **The tension.** Most Rise titles that worked carry a twist or a turn:
   QUIET gODS (lowercase g), What Makes JESUS Mad?, The God You *Thought* You Knew.
3. **Ten image ideas across three registers**, at least three each:
   - *Object*: one physical thing that IS the idea (golden calf, cassette, movie ticket,
     torn bills, an empty table).
   - *Scene/world*: a place or moment (stone arch in a flower field, running feet).
   - *Type*: the words themselves do the work (huge distressed JESUS, HURT outlined
     with the speaker stepping through it, letters filled with statue texture).
4. Cut every idea that does not make **literal sense** to a guest, that needs a church
   word explained, or that is the first cliche anyone would reach for (cross on a hill,
   sunrise, open Bible, generic hands raised). Keep the best 3-5.

Show this step in two or three lines on the board. The team often wants the idea
even when they reject the picture.

## Step 2: choose distinct worlds (the anti-generic step)

Read [references/lanes.md](references/lanes.md) and look at the two library sheets
before choosing:
- `library/2026-series-key-art-sheet.jpg` (every 2026 series, the approved key art)
- `library/_youtube/2023-2025-message-thumbnails-sheet.jpg` (2023-2025 series as they
  appeared on YouTube)
- `library/_milestone/README.md`: Milestone Church, whose
  series art Rise admires. Use its principles:
  the title is the art, one metaphor, 2-3 colours pulled from the image, grain on
  everything, type and image woven together once. Never its actual designs.

Pair each kept idea with a lane. The set must pass **every** divergence rule:

1. **Different lanes.** No two options from the same lane.
2. **Different on three axes.** Any two options differ on at least 3 of: tone
   (light / mid / dark), image source (photo / illustration / type-only / collage /
   3D object), title type character, palette family, composition.
3. **At least one light or mid option.** Recent series ran dark; lighter and "pop"
   looks (Blessed, Phobia, Love Songs) are wanted.
4. **At most one dark cinematic option.** That is Claude's default; it gets one seat.
5. **At least one type-led option** where the words are the image.
6. **Recency.** Read the newest library entries (by date in the folder name). Do not
   repeat the lane of either of the two most recent series.
7. **Fit.** Use the lane's "fits" line; a playful lane on a grief series fails even if
   it is distinct.

Write one line per option naming its lane and its nearest Rise exemplar, so the team
can say "more like Love Songs" in their own vocabulary.

## Step 3: spec each option

Per option, fill the card in [references/option-card.md](references/option-card.md):
name, the one image idea, lane + exemplar, title treatment (type character, case,
size, any twist), palette (3-4 hexes + one accent, checked against the last three
series), composition, and how it carries to a 4x6 invite front and a 9:16 story.

Hard rules (full list in [references/taste-rules.md](references/taste-rules.md)):
- 2-7 words on the title graphic. No URLs, week labels or footer bars.
- One display face plus one quiet support face. Every series gets its own display
  face; there is no house display font.
- Body or support text weight regular or heavier. Nothing thin on screens.
- No green as the dominant stage colour.
- Logo: small Rise icon bottom-right, or the wordmark centred under the title. Never
  under a full-bleed layer where it cannot be seen.
- Imagery must make literal sense. Layered beats flat: a layer behind the subject
  that carries meaning (the 2025 money art's flowers = growth).
- Not AI-looking. No plastic skin, waxy sheen, impossible hands, garbled background
  lettering, or over-symmetrical "render" lighting. If a plate looks generated,
  regenerate it or move that option to a type-led or illustrated lane.
- A dark option needs one accent that pops (QUIET gODS gold); dark-on-dark fails.
- If an option leans green, add a neutral or black alternate of it.
- Spell-check the title letter by letter in every render. Misspelled art has shipped
  before.

## Step 4: render

Pick the first route the session supports. State the route and any credit cost
before rendering.

**A. Canva (default).** Per option:
1. `generate-image` for the **plate only**, LANDSCAPE_16_9, using the lane's plate
   prompt from lanes.md filled with the option's idea and palette. Always end the prompt
   with "no text, no letters, no logos, leave clear space <where the title goes>".
   Image models misspell titles; type is never generated into the plate.
2. Build the comp as a 1920x1080 Canva page: plate as an image layer, title and
   support line as live text, per `rise-canva-build`. Name the file
   `<Series> <YYYY> Key Art Options`, one page per option.
   A type-led lane may skip the plate and be built from shapes and text alone.

**B. Claude Code with Chrome.** Generate plates as above (Canva `generate-image`, or
another image model you have access to), then set the type in HTML/CSS over
the plate and render 1920x1080 PNGs with headless Chrome. Real fonts, exact spelling,
free. Kill the browser when done.

**C. No image tools.** Build type-led and flat-shape options in code (HTML/SVG or
Pillow), and give photographic options as a written plate prompt the team can paste
into Canva. Say plainly which options are comps and which are descriptions.

## Step 5: check, then show

For every comp, before anyone sees it:
- Title spelled exactly as given.
- Run `python tools/palette.py <comp>`: bottom-third brightness, tone, palette.
  Confirm the set really spans light and dark (the numbers, not your impression).
- **Spread check (measured):** no more than two options may share a tone AND a palette
  family (same top-2 hues). In the first test run (Whole, 2027) three of four options
  came out light warm-cream; each was distinct in idea and type, but on a phone they
  blurred. Re-colour or regenerate one until the set spans at least two tones and three
  palette families.
- Lay all options side by side. If two could be mistaken for each other at phone size,
  replace one. This is the check that matters most.

Deliver **one board** with every option labelled (art, name, lane
+ "like <exemplar>", the one idea in a sentence, palette swatches, invite-front line),
then each option as its own full-size file. Decisions are made by reacting to options,
not drafts, and fast; make them easy to compare on a phone.

Never post or send anything. Draft the board and stop.

## After they pick

- Feedback on the board ("more like 2", "lighter", "not that font") goes
  through `rise-creative-feedback`; if it is a rule for every series, it becomes a
  line in `references/taste-rules.md`.
- Add the chosen art to the library: `library/<YYYY>-<slug>/key.jpg` (via
  `tools/palette.py <art> --thumb ...`) plus a `card.md`, and the rejected options as
  `alt-N.jpg`. The library is what keeps this skill's taste current; a skill that never
  learns which options won drifts back to generic.
- The approved graphic goes to `<Series>_<YYYY>_Master/00_START-HERE/Approved-Graphic/`
  and `rise-series-kit` builds everything else from it.

## Rights

Rise's own art in `library/` is Rise's. Milestone and any other church's art in
`library/_milestone/` is a private style reference: never copy it, never pass it to an
image model as a reference, never ship anything recognisably theirs.

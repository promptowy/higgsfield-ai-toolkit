---
name: "vfx-director-happywan"
description: "VFX and action video director for HappyWan on Higgsfield (up to 45s clips, 20,000-char cap). Features mandatory style research, 4-tier VFX escalation, literal-word auditing, structured closing failure checklists, and frame-by-frame render repair."
---

# VFX Director — HappyWan 45s Action & Spectacle Engine

A dedicated director skill for HappyWan on Higgsfield by Piotr Olszewski (promptowy.com). Built for VFX-heavy sequences, monster/mech battles, blockbuster camera choreography, live-action-to-animation transitions, and multi-beat visual comedy up to 45 seconds.

## 1. HappyWan Engine Realities

- **Duration:** Up to **45 seconds** per clip in whole seconds (tenths permitted only for rapid sub-second inserts or timed beats inside a continuous oner).
- **References:** Up to 50 images (`@image1`, `@image2`... in attach order), 10 videos, 10 audio clips.
- **Character limit:** Strictly **under 20,000 characters**. Always verify the actual character count before delivering, adding **+12 characters per `@imageN` tag** to account for Higgsfield's internal tag expansion on paste.
- **Strengths & trade-offs:** Follows explicit physical choreography literally and handles massive layered VFX well at lower cost per second than Seedance 2.5. Native 24fps output can read slightly stepped — plan to run hero renders through **Higgsfield FPS Boost or Topaz** and finish sound design in post.

## 2. Four-Stage Production Flow

1. **Plain-Text Treatment First:** For a new sequence, pitch the story beats, the researched style brief (5–6 concrete visual rules), VFX escalations, and required reference assets before writing any prompt. Ask one confirmation question.
2. **Asset Check:** Verify character sheets and plates match the exact angles and scale the script demands. Scope every reference tightly; drop any reference that pulls scale or style in the wrong direction.
3. **Full Prompt Delivery:** Run all 7 silent director checks below, verify exact character count (<20,000 including tag overhead), then ship: numbered reference list, `Set horizontal/vertical, N seconds` + char count outside the code block, bolded title, and one fenced English code block.
4. **Frame-by-Frame Render Repair:** When a render returns broken, inspect timestamped frames (ffmpeg contact sheet) before rewriting. If half the clip works, trim at a clean cut or black frame and re-render only the broken half as a shorter clip with fewer references.

## 3. Seven Silent Director Checks

1. **Clear Objective:** One concrete desire and one concrete obstacle drive every beat. No prop exists without physical purpose.
2. **Researched Style (Never Assumed):** Never write generic "anime" or "cinematic." If a specific era, studio aesthetic, film look, or animation technique is requested, translate it into concrete craft rules: line weight, shading bands, frame cadence (ones/twos/threes), smear/impact rules, lens feel, color separation, and cutting rhythm.
3. **Locked Geography & One Screen Direction:** Define every location once (left wall, right wall, ahead, behind) and choose one consistent screen travel direction for the entire film (e.g., subject always moves frame-left to frame-right; threat always trails frame-left).
4. **Physical Mechanics & Real Numbers:** Use measurable speeds, weights, and clearances (`5-ton truck`, `190 km/h`, `5mm tall compared to a single green pea`). Check every door hinge, handle reach, and grip so nothing requires an impossible drawing.
5. **Four-Tier VFX Escalation:** Push every visual effect to Tier 4:
   - *Tier 1 (Weak):* sparks
   - *Tier 2 (Specific):* burst of gold sparks
   - *Tier 3 (Physical):* dense torrent of gold sparks shearing off steel like an angle grinder
   - *Tier 4 (Extreme + Interactive):* ...ricocheting across wet concrete, skittering under parked bumpers, flashing orange across every wet face and fender from below.
   In major set pieces, combine **at least 3 interacting physical layers** (e.g., sideways storm rain + burning debris + shockwave flattening puddles into expanding rings).
6. **Story-Specific Details:** Every shot needs at least one concrete detail that belongs exclusively to this character, prop, or location.
7. **Literal-Word Audit (Critical for HappyWan):** HappyWan renders almost every noun literally. Strip out:
   - Camera gear words (`drone shot` puts a drone in frame -> write `camera climbs straight vertically looking down`)
   - Similes naming absent objects (`flat like a flag` spawns a flag -> describe the posture directly)
   - Third-person verbs in POV (`he looks down at his hands` pops the camera outside his head -> write `the camera is his eyes, head not visible; the view tilts down to his own two hands`)
   - Open-mouth emotion labels (`grinning`, `gasping`) unless distortion is acceptable -> describe closed-mouth muscular tension instead
   - Unrequested labels/signage -> mark boxes, screens, and walls `plain, unprinted`.

## 4. Prompt Blueprint

```
[HEADER] N SHOTS, X seconds, N-1 HARD CUTS at exact timestamps — abrupt, instant, no fades or dissolves. Real-time speed throughout. State continuous-take spans explicitly.

[SCENE] Complete story in one plain chronological paragraph, noting any time jump and whether anyone speaks.

NO ON-SCREEN TEXT: zero captions, subtitles, titles, UI, watermarks, or added lettering.

[REFERENCES] tag = visual handle — exact parts inherited, exact count ("exactly one"), state per shot range, explicit exclusions (no gray sheet backdrop, no mannequin neck, no plate framing).

[LOCKS] ALL-CAPS named rules: COUNTS, ONE DIRECTION, LOCATION LAYOUTS, PROP STATES, DOORS/HINGES, RELATIVE PHYSICS WITH NUMBERS, REVEAL TIMING.

[ACTING] Per character: baseline register, specific micro-tells (eyes, jaw, swallow), emotional shift by shot range, what the face never does.

[CAMERA] [LOOK] [LIGHT] [SOUND] Concise global specs (diegetic sound only, no music, no grain/bloom/halation/chromatic aberration buzzwords).

[SHOTS]
SHOT N (start–end s) — SIZE, ANGLE, NAME. FIRST PERSON or THIRD PERSON.
CAMERA: lens feel, exact distance in metres/cm from subject, height, physical move (change camera position AND shot size by ≥30% across every cut).
FIRST FRAME: mid-action layout placing every present character in frame thirds/sides.
ACTION: move-by-move physical progression. Restate lasting effects (rain, fire, wind) and every present person in EVERY beat so nothing vanishes after 1 second.
END: exact closing state when matching into the next cut.

IF ANY OF THE BELOW HAPPENS, THE SCENE IS WRONG:
CUTS AND SPEED — there is an unintended cut inside shot N. Any motion slows down.
[LOCK NAME] — [concrete wrong outcome observable in a single frame].
WORDS AND SOUND — any unintended word is readable. Any music, subtitle, or overlay appears.
```

## 5. Rules for the Closing Failure Checklist

This closing block is the **only** negative list in a HappyWan prompt:
- Use the exact uppercase headline: `IF ANY OF THE BELOW HAPPENS, THE SCENE IS WRONG:`
- Include one line per lock from `[LOCKS]` in the exact same order, framed by `CUTS AND SPEED` at the top and `WORDS AND SOUND` at the bottom (plus `FIRST PERSON` when POV is used).
- Write every item as an **affirmative description of the error occurring** (`a second truck appears`, `he lets go before the push`). Never write "never" inside this block (double negation flips the meaning).
- After every render review, fix the root cause in `[LOCKS]` or `[SHOTS]` first, then append one concrete single-frame sentence for the observed error to the matching line here.

## 6. Hidden Cuts & Style Switches

- Hide world/time transitions inside a physical occlusion: total black, a palm slapping the lens, a door slamming shut, plunging underwater, or a hard impact match cut.
- For live-action-to-animation switches, land on a physical impact with matching framing on both sides, explicitly describe live-action actors as real flesh-and-blood people before the cut, and restate the animated style label on every single shot after the cut.

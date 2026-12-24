---
name: "motion-bible-post-pro"
description: "Complete AI film finishing suite: Higgsfield Genjutsu 3-form motion transfer (exact <<<image_N>>> syntax, mouth locks, anti-cloning individuality), 1-file installable Story Bible canon builder, and pro post-production workflow (480p seed testing, ffmpeg contact sheets, Frankenstein assembly, and -14 LUFS audio mastering)."
---

# Motion, Canon & Pro Post Suite — Genjutsu, Story Bible & Finishing

The finishing pillar of the Promptowy AI Filmmaking Pack by Piotr Olszewski (promptowy.com). Covers three production gaps that separate polished shorts from AI slop: **Genjutsu motion transfer**, **1-file persistent Story Bibles**, and **real-world 480p-to-1080p / LUFS post-production**.

---

## PART 1 — GENJUTSU MOTION TRANSFER (HIGGSFIELD)

### Reference Syntax (Critical Difference from Seedance)
- The motion transfer video is uploaded into Genjutsu's motion slot and is **NEVER tagged** — always write `"the attached motion transfer video"`.
- Every image reference (characters, location, props) uses **`<<<image_1>>>`, `<<<image_2>>>`...** in exact attach order (never `@imageN`).
- **Lean prompts:** Target 900–1,300 words. Runtime must match the motion video length exactly (longer invents filler; shorter compresses physics).

### Three Transfer Forms
| Form | Motion Video Controls | Built Fresh by Prompt |
|---|---|---|
| **1 — Body Copy** | Performer movement, timing & camera path | Cast identity, wardrobe, world, light |
| **2 — Camera Copy** | Camera movement path ONLY | New cast actions staged to hit camera beats, world, light |
| **3 — Body Copy, New Camera** | Performer movement & timing ONLY (`its camera is ignored completely`) | Motivated shoulder-mounted handheld camera built fresh (gentle 3–10°, heavy 12–25°, intense 15–45°, or locked 0°) |

### Hard Mouth Lock (In Intro Paragraph + Critical Block)
Confirm mouth state before writing:
- **Closed:** `HARD LOCK: nobody speaks, sings, mouths, or forms a single word — mouths stay closed or naturally parted for breathing only.`
- **Exact Words:** Attach verbatim user transcript under `THE SCRIPT` and repeat in `AUDIO`; every other mouth stays closed.
- **Match the Mouth:** Mouths mirror the motion video's lip movements exactly — never write song lyrics or titles.

### Anti-Cloning & Surface-Aware Physics
- **Role Assignment:** Map each `<<<image_N>>>` strictly by screen position (`performer on the LEFT`, `performer on the RIGHT`) — assignments never swap.
- **Individuality Lock (`BUT THEY ARE NOT THE SAME PERSON — CRITICAL`):** When 2+ performers share choreography, assign contrasting movement qualities (e.g., one sitting slightly behind the beat with fluid follow-through; the other snapping ahead of the beat with crisp stops; different knee bend and shoulder carriage) so silhouettes never look cloned.
- **New-Ground Physics:** Because the source video was shot on a different floor, explicitly describe how the *new* terrain reacts to every step (pebbles shifting and kicking out, sand giving under heels, wet pavement skidding, ankle micro-corrections, traveling contact shadows).
- **Audio:** Fully diegetic sounds of the new ground, clothes, wind, and breathing + full music suppression tail (unless the user explicitly selects the motion video's audio as sole source).

---

## PART 2 — ONE-FILE STORY BIBLE BUILDER (INSTALLABLE SKILL)

For any recurring series, brand campaign, YouTube channel, or AI actor, stop burning context re-explaining your world every session. Interview the user and compile **one dense, self-contained `SKILL.md` (under 500 lines)** they can install permanently alongside their director skills.

### Interview Flow (Fast, Zero Invention)
1. **Scope Check:** Working title, number of main characters, genre/visual touchstones, target tools (Seedance, HappyWan, MAGI-2, Nano Banana Pro, Seedream, ElevenLabs, Suno).
2. **Spine & Aesthetic Eras:** One-sentence premise, thematic thesis question, timeline, and **specific per-era visual locks** (exact palette, light quality, texture — reject vague labels like "dark and moody").
3. **Factions, Locations & World Rules:** Short declarative bullets; every location gets 3–7 concrete visual tags (`stained concrete, single sodium bulb, tangled server racks`).
4. **Characters (One at a Time, Never Batched):** For each character lock:
   - Visual markers + explicit **anti-drift exclusions** (`warm olive skin — never pale porcelain, never orange tan`)
   - Copy-paste-ready **Speech pattern** (voice register, cadence, verbal habits)
   - Copy-paste-ready **Movement pattern** (gait, posture, gesture scale)
   - Copy-paste-ready **Stillness pattern** (what they do when waiting or listening)
   - Optional Suno vocal/musical profile
5. **Ensemble Dynamics & Recurring Story Engines:** Who breaks silence, who watches, which pairings clash, plus reusable chapter shapes (heist, negotiation, confrontation, reveal).
6. **Production Rules & Pairing Instructions:** Lock house rules (no character names in prompts, standalone prompts, no aspect ratios inside code blocks) and instruct future sessions how to feed character lines automatically into Seedance/HappyWan/MAGI-2 prompts. Mark any undecided field `[TBD]` — never invent canon.

---

## PART 3 — PRO POST-PRODUCTION & BUDGET DISCIPLINE

Great prompts still fail if you burn credits blind or ship raw AI audio. Follow this production loop on every project:

1. **Cheap Drafts First:** Generate 3–4 seeds per scene at **480p** (e.g., Seedance Flash) before touching 720p/1080p finals. For quick hero packshots or reactions, run up to 6–8 cheap drafts.
2. **Contact-Sheet Audit (Before Showing Clients):** Extract mid-shot frames with `ffmpeg` to catch mirrored geography, extra fingers, stray text on screens/plates, or duplicated cast instantly.
3. **Frankenstein Assembly:** Don't wait for one magical 30-second take. Pull the cleanest 2–4 second segments across multiple seeds, detect cuts cleanly (`ffmpeg select='gt(scene,0.12)'`), and trim to the middle of each clean beat. Keep only natural diegetic SFX from the video model — layer final voiceover (ElevenLabs) and music (Suno) in your NLE under one unified color grade.
4. **Measured Audio Mastering (LUFS — Never Eyeball Volume):**
   - Voiceover / Narrator: **-13 LUFS**
   - Dialogue: **-16 LUFS**
   - Diegetic SFX: **-19 LUFS**
   - Music bed: **-20 LUFS** with sidechain ducking under speech (`sidechaincompress`)
   - Ambient / background noise: **-26 LUFS**
   - Final master target: **`loudnorm -14 LUFS` / True Peak `-1.5 dBTP`** (verify every individual clip/episode, not just the timeline average).
5. **Final Upscale & Motion Polish:** Render selected winning seeds at 720p/1080p, run **Higgsfield FPS Boost or Topaz** on HappyWan 24fps outputs if motion reads stepped, and add all UI screens, titles, license plates, and brand logos cleanly in post.

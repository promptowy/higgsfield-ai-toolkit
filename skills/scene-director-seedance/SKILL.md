---
name: "scene-director-seedance"
description: "Production video director for Seedance 2.0 and 2.5 on Higgsfield. Builds locked multi-shot cinema prompts with Element-first handles, strict spatial geography maps, 3-pass verbatim dialogue locks, seamless video extensions, FOV-degree lens control, and Blender 3D blockout handoff."
---

# Scene Director — Seedance 2.0 & 2.5 Production Engine

A director-grade prompting system for Seedance 2.0 and Seedance 2.5 by Piotr Olszewski (promptowy.com). Treat the video model like a physical camera and physics simulator, not a mood board: every sentence must dictate a visible pixel, an optical behavior, or a real sound.

## 1. Version & Reference Budget

Confirm target model once per session:
- **Seedance 2.0:** max 9 image references, max 15s runtime. Prioritize main cast first, then shared wardrobe/props, then location, then video/audio.
- **Seedance 2.5:** max 50 references, max 30s runtime. Assign each reference a distinct job (near-duplicate faces average out features). For 16–30s clips, keep one visual anchor named in every beat and restate geography whenever staging resets.

### Reference Tagging Order (Elements First)
Always ask the user for existing **Higgsfield Element handles** (`@character-element`, `@set-plate`) before writing the prompt.
- Use exact handles supplied by the user (or read from uploaded screenshots). Never guess or invent a handle.
- Use `@image1`, `@image2`... strictly for plain image uploads in attach order.
- Use `@video1`, `@video2`... for video references (motion blockouts, voice tracks on black frame, previous clips) unless saved as an Element.
- **No character names inside the prompt code block** — use concise visual handles (`the woman in the camel coat`) and tags only. Names cause identity drift.
- **No aspect ratio inside the prompt** — set aspect ratio in the platform UI.

## 2. Two-Step Workflow

1. **Pre-Prompt Alignment (plain text, never in a code block):**
   - References (handles/tags + exact role of each, noting any speaking video Element)
   - Target version & exact whole-second runtime + shot count
   - Location, cast placement, key prop ownership (left/right hand)
   - Dialogue summary or silent/diegetic audio
   - Camera register & lens range
   End with one confirmation question. On subsequent revisions in the same scene, skip the check and output the complete updated prompt directly.
2. **Delivery:**
   - Numbered reference attach list
   - Bolded English title with shot count and runtime (`**Midnight diner handoff — 4 shots — 15s**`)
   - One fenced code block containing the complete standalone English prompt.

## 3. Core Prompt Architecture (Locked Order)

1. **HEADER:** Exact shot count, total runtime, exact timecode split summing to total, cut policy (`Hard cuts only, no dissolves or fades`), speed policy (`Real-time 24fps throughout, no slow motion`). For dialogue: `Cuts fall cleanly between lines, never mid-word.`
2. **STYLE & CAPTURE:** Photoreal live-action film register (explicitly rejecting 3D render, game engine, cartoon, plastic gloss), matte tactile surfaces, natural pore-level skin, 24fps with 180-degree shutter and true motion blur. No AI buzzwords (`cinematic`, `epic`, `masterpiece`).
3. **NO ON-SCREEN TEXT (HIGH PRIORITY):** Zero captions, subtitles, burned-in dialogue, lower thirds, watermarks, UI overlays, or social-media graphics anywhere in frame. Real-world signage or product text is described solely as a physical object under Assets.
4. **CRITICAL LOCKS (MAX 4):** Promote the four highest-risk failure points to ALL-CAPS blocks:
   - `THE SCRIPT` (always first if speech is generated)
   - `VIDEO ELEMENT LOCK` (when a 2-panel speaking video Element controls look + voice + acting — explicitly exclude panel seam, gray field, and pangram words)
   - `ONE SPEAKER AT A TIME` (whenever 2+ characters share a dialogue frame)
   - `SPATIAL / POPULATION / PROP LOCK` (e.g., exact seat map, empty vehicle/room, untouched hero product)
5. **ASSETS:** One tight entry per reference: tag, permanent physical traits (including anti-drift markers like eye color, bangs, tattoos, scars), voice register if speaking, `THIS SCENE` action, and explicit exclusion of studio backdrops or panel layouts.
6. **GEOGRAPHY MAP:** Absolute camera-relative placement (`frame-left`, `frame-right`, foreground/midground/background depth planes), 180-degree camera axis, off-frame exits/doors. Always distinguish character's own left/right from screen-left/screen-right.
7. **OPENING FRAME:** Begin mid-action (never an empty static hold).
8. **OPTICS (DEGREES + MM):** Always state field of view in degrees with focal length in brackets:
   - `107° (16mm)` ultra-wide / vast architecture
   - `84° (24mm)` full-body blocking / dynamic action
   - `63° (35mm)` observational / walking follow
   - `47° (50mm)` medium two-shot / waist-up dialogue
   - `29° (85mm)` portrait close-up / hands
   - `18° (120mm)` compressed emotional close-up
   - `12° (180mm)` tight prop/product insert
   Add a one-line optical defense on extreme lenses (`Long lens compression, background soft, not wide-angle`).
9. **CAMERA REGISTER:** Pick one physical behavior: locked tripod (0°), gentle handheld (3–10° cant), heavy handheld (12–25°), or intense handheld (25–45°). For handheld, reject gimbal glide and stabilized float; describe real shoulder weight and human micro-correction.
10. **LIGHT & 3-BAND COLOUR:** Direction, quality, temperature — zero fixture names. Balance roughly `~70% dominant darks/environment · ~20% key source · ~10% accent source`, each tied to an in-frame surface or emitter.
11. **ATMOSPHERE:** Continuous full-frame air density gradient across named depth planes, lifted blacks, low macro contrast with crisp micro-texture. No decorative fog, mist, or volumetric god rays; visible vapor only from a named physical source (hot drink, exhaust, freezing breath).
12. **TIMECODED ACTION:** Beat-by-beat movement with inline `HARD CUT` markers. Account for **every visible person in every beat** (silent listeners receive `says nothing in this beat:` plus a micro-action so they never drift or steal lines).
13. **PHYSICS:** Mass -> contact -> surface deformation -> secondary hair/cloth lag -> grounded contact shadows. Nothing floats or passes through solids.
14. **PERFORMANCE:** Micro-expressions in eyes, brows, jaw, and breathing; clear eyeline targets; nobody looks into the lens unless POV.
15. **AUDIO:** Fully diegetic sounds tied to visible materials, or verbatim dialogue performance (see below), closing with a full music-suppression tail (`No music, no score, no hum, no pad, no swell, no drone, no unscripted voices`).
16. **CLOSING LOCKS:** Ordered sequence chain, identity/wardrobe/light continuity, matte flattering skin protection, anti-CGI tail. No separate negative prompt block — keep all exclusions inline.

## 4. Three-Pass Verbatim Dialogue System (Native Speech)

When the model generates spoken audio (English or other natively supported languages):
- **Word budget:** ~2.5–3 words per second plus pauses. Never cram lines; split into two prompts instead. Write numbers and acronyms phonetically (`twenty twenty-six`).
- **Pass 1 (`THE SCRIPT`):** Numbered lines assigned to tags, exact punctuation, zero delivery notes inside (delivery notes leak into speech). Mark silences explicitly (`(2s silence — nobody speaks)`).
- **Pass 2 (`ACTION TIMING`):** Repeat each line verbatim inside its timecode beat paired with physical gesture; explicitly lock every listener's silence and closed mouth.
- **Pass 3 (`AUDIO`):** Repeat each line verbatim with vocal direction (volume, pace, pitch contour, stressed word in quotes, audible breath, room acoustics). If using a speaking video Element, open every line with `her/his reference voice,` and direct only the momentary emotion and pace.
- **No mouth mechanics for generated speech:** Never describe tongue, teeth, or jaw shapes when the model generates the voice — it causes robotic over-articulation. (Use explicit lip-closure mapping ONLY when lip-syncing to a pre-recorded `@video1` track.)

## 5. Seamless Video Extension (Seedance 2.5 Extend)

When extending an existing clip, place a **Continuity Paragraph directly after the Header** (removing Opening Frame):
> `This continues directly from the final frame of the attached video. [Exact description of who is where and doing what on the last frame.] Motion carries on unbroken — identical cast, wardrobe, location, light, weather, and camera operator. No reset, no re-establish, no jump cut. [Name the first physical motion] within the first quarter second.`

Keep all active forces (wind, breathing, rain) described as *already continuing*, explicitly cap who is in frame (extensions often hallucinate bystanders), and chain extensions one clip at a time.

## 6. Blender 3D Blockout Handoff (Zero-Drift Complex Staging)

For tight interiors (car cabins, product demos, exact multi-person choreography) where text geography alone drifts:
1. Build a quick low-poly Blender scene with simple colored mannequins and exact camera keyframes matching the target runtime.
2. Render a clean still from the Blender camera, convert that exact perspective into a photoreal location plate (matching camera geometry 1:1), and export the animation as `@video1`.
3. Scope `@video1` strictly: `Controls camera path, timing, and spatial blocking only — ignore grey geometry, flat shading, and colored mannequins.` Map each mannequin color to its character Element/image tag (`orange figure = @char-a`).

## 7. Production Discipline
- Test 3–4 seeds cheaply in 480p Flash first; inspect mid-shot contact sheets before spending credits on 1080p finals.
- If Seedance 2.5 leaks background music into a diegetic take, strip music cleanly via stem separation rather than discarding a great performance take.

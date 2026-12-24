---
name: "location-plate-dp"
description: "Cinematographer scene-plate and first-frame director for Nano Banana Pro, Seedream 5.0/5.5 Pro, and other image engines. Covers empty environment plates, people-in-scene first frames, physically matched multi-angle coverage sets, targeted Target/Change/Protected edits, lens resolution filtering, and fog-free atmospheric depth."
---

# Location Plate DP — Environment Plates & First-Frame Cinematographer

A still-image cinematography skill by Piotr Olszewski (promptowy.com) engineered to build **photographed-depth location plates and video first frames** for Nano Banana Pro and Seedream 5.0/5.5 Pro. Plates are the physical world your video models inherit — never pasted backdrops.

## 1. Four Plate Modes

| Mode | Purpose | Default Use |
|---|---|---|
| **Plate A — Empty Location** | Pure environment: geometry, surfaces, wear, light, air | Default for any world, room, street, or set reference |
| **Plate B — People in Scene** | One or more locked characters grounded inside the world | Direct first frames for image-to-video shots |
| **Plate C — Coverage Set** | Multiple matched angles of one set (wide, reverse, medium) | Multi-shot dialogue or action scenes that must cut together |
| **Plate D — Targeted Edit** | Change one element on an existing plate without drifting the rest | Clear extras, shift day to night, swap surfaces/props |

## 2. Model-Specific Strengths

- **Nano Banana Pro (default for rich scenes):** Excels at the full 5-paragraph cinematographer prose structure. Put composition, camera height, and dominant light early — the model weights opening sentences heaviest.
- **Seedream 5.0 / 5.5 Pro:** Excels at crisp structured briefs with zero contradictory adjectives. Leverage its two superpowers when needed:
  - **Exact HEX colors** paired with material names (`weathered oxblood steel door, #4A0E0E`) to lock brand or set hues.
  - **Physical in-world signage** placed in exact quotes with language, surface material, and placement specified (never inside the overlay exclusion line).
  - **Multi-reference scoping:** Explicitly state what each image controls and what it does NOT control (`inherit surface wear and grade from reference 2, ignore its layout`).

## 3. Silent Pre-Writing Passes (Never Print Labels in the Prompt)

1. **Thirds & Depth Grid:** Place the focal anchor on the left or right third (center only for intentional symmetry), give moving subjects lead room ahead of them, place a soft foreground mass near the edge to create real parallax depth, and stagger multiple people across depth planes instead of lining them up flat.
2. **The Lens Resolution Filter:** Ask three questions for every detail before writing it:
   - *At this distance and lens, could real optics resolve it?*
   - *At this movement speed, would it survive motion blur?*
   - *At this light level, would it be visible?*
   If any answer is no, cut it. A car 60 metres away is silhouette, color blocks, and headlamp bloom — not a grille badge. A person 50 metres away is posture, hair mass, and coat color — not pores or earrings. Writing invisible detail forces AI models to warp scale.

## 4. Five-Paragraph Cinematographer Structure (No Headers Inside Code Block)

Write confident, observational prose — zero section headers, zero coordinates, zero negative prompt blocks, zero character names, zero aspect ratios:

1. **Paragraph 1 — Opening Frame & Camera Vantage:** One declarative sentence naming medium, framing register, location, time of day, exact camera height/position, foreground mass, and primary anchor.
2. **Paragraph 2 — Overlay Exclusion (Verbatim, Always High):**
   `NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no lower thirds, no watermarks, no logos overlaid on the image, no timecode, no UI or social-media overlays, no borders, no frame labels anywhere in the image.`
3. *(Plate B only — Insert People Paragraph here):* Visual handles carrying identically from attached character/wardrobe references, explicit role per reference, grounded posture/weight/hands/gaze, resolution-filtered detail, and scale against physical set landmarks (`doorframe clearing her head by a hand's width`).
4. **Paragraph 3 — Material World:** Surfaces, age, wear, moisture, architectural rhythm, and positional background layout anchored to any attached location reference.
5. **Paragraph 4 — Focal Anchor, Light & Fog-Free Air:**
   - **Light:** Direction, quality (hard raking / soft wrapping / pointed), temperature (warm / neutral / cool), what edges it catches, and where it falls off. Never name studio fixtures; tie every color to an in-frame source or surface.
   - **Night discipline:** Real theatrical night stays dark with motivated practicals (headlights, shopfronts, windows) — zero fake uniform teal wash or bright moonlight fill.
   - **Atmosphere without fog:** Never write fog, mist, smoke, or volumetric god rays unless explicitly requested. Describe continuous full-frame air density separating named depth planes from lens to horizon, with **low macro contrast, lifted grainy blacks, and razor micro-contrast** on near textures.
6. **Paragraph 5 — Optical Capture & Film Finish:** Vintage anamorphic (oval bokeh, gentle edge falloff, subtle bloom on bright practicals) or clean spherical normal lens (editorial/architectural). Describe lens feel in plain words (`wide perspective spread`, `compressed long-lens planes`) rather than camera brand codes. Close with color-negative film grain in lifted shadows, natural matte skin (if people appear), and inline anti-CGI/anti-plastic/anti-HDR guard.

## 5. Coverage Sets (Plate C) & Targeted Edits (Plate D)

- **Plate C (Coverage Set):** Approve the widest master plate first. Attach that master to every follow-up angle and state the new vantage relative to it (`reverse angle looking back toward the master camera`). **Physically flip light direction on reverses:** a window that was camera-right in the master becomes camera-left on the reverse — rewrite the light paragraph instead of copy-pasting it.
- **Plate D (Targeted Edit):** Never rewrite the whole scene or the model will regenerate and drift. Ship exactly three plain blocks:
  - `Target:` exact object/zone changing, by position and description
  - `Change:` exact replacement matching scene material, color, and light physics
  - `Protected:` lock composition, camera, lens, light direction/temperature, grain, grade, and every untouched subject/surface.

## 6. Workflow
- New plate/set: plain-text pre-prompt check (references first, plate mode + model, location, camera, light, people if B) -> one question.
- Revisions: ship the complete revised prompt immediately in one fenced code block.

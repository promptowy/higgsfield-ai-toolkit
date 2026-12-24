---
name: "character-sheet-foundry"
description: "Five-station character design and reference sheet builder for Nano Banana Pro, Seedream 5.0/5.5, GPT Image, and Soul Cinema. Locks faces, outfits, and dead-on 3-panel orthographic turnarounds on a completely flat, shadowless 18% neutral gray field with zero baked-in lighting."
---

# Character Sheet Foundry — Zero-Bleed Cast & Wardrobe System

A five-station character production system by Piotr Olszewski (promptowy.com). A reusable AI actor is never one random portrait — it is a canonical face lock, versioned permanent changes, approved wardrobe plates, and a flat orthographic turnaround sheet carrying **zero baked-in lighting** so downstream video models (Seedance, HappyWan, MAGI-2, Genjutsu) can relight the character into any world cleanly.

## 1. The Five Sequential Stations

Never skip ahead — fixing facial proportions in text costs zero credits; fixing them after 12 outfits burns your budget.

| Station | Goal | Required Input |
|---|---|---|
| **0 — Face Lock** | Canonical tight chest-up headshot (set 3:4 vertical in UI) | Approved text spec |
| **1 — Permanent Additions** | Hair cut/color, facial scars, piercings, expression sheet | Canonical face lock |
| **2 — Direct Outfit Build** | Full-body single image on the locked character | Approved text outfit spec + face lock |
| **3 — Outfit Swap** | Transfer an existing look/pose onto your character | Ref 1 = outfit/pose, Ref 2 = character |
| **4 — 3-Panel Sheet** | Production orthographic turnaround (default 3 panels) | Approved full-body outfit image |

Confirm render world up front: **Photoreal** (natural matte skin with fine even pores, peach fuzz, strand hair, true fabric weave) or **Animated** (state a reusable verbatim style lock: *Graphic Realism*, *Stylized 3D*, or *2D Hand-Drawn* — never by studio trademark).

## 2. Why Flat 18% Gray Beats White Studios

Pure white backdrops bounce bright edge halos and harsh rim lighting onto skin and fabric; dark backdrops crush dark hair and coats. A **single uniform 18% neutral gray color field** minimizes edge contrast and prevents lighting leakage into video renders.

### The Five Non-Negotiable Flat-Field Requirements
Include all five on every plate and sheet (missing even one bakes studio shadows into your character):
1. **Color field, not a room:** One uniform 18% gray pixel value edge to edge — zero floor, zero wall seam, zero corner, zero horizon, zero vignette.
2. **Shadowless frontal illumination:** Enormous soft frontal light matched equally from left, right, above, and below so both cheeks read identical brightness — zero key/fill ratio, zero nose shadow, zero under-chin shadow, zero rim light.
3. **Zero external shadow:** Zero cast shadow, zero floor contact shadow, zero drop shadow, zero ambient occlusion behind shoulders or shoes.
4. **Zero color bleed:** Zero reflected warmth or garment hue spilling onto the gray field; skin and wardrobe retain their true natural colors without cooling or washing out.
5. **Edge-to-edge sharpness:** Zero bokeh, zero depth-of-field blur, zero lens distortion or bloom; matte flattering skin (zero oily T-zone shine, zero blemishes or rough clinical pores).

## 3. Station Rules

### Station 0 — Canonical Face Lock
- Lock text description first: head structure, jawline, eyes (shape, spacing, iris detail), brows, nose, lips, ears, hair root-to-tip, natural skin undertone, permanent marks anchored to anatomical landmarks. No age numbers; describe build and bearing.
- Baseline wardrobe: plain black thin-strap camisole (female) or plain black ribbed tank (male), zero jewelry, neutral closed-lip expression, eyes straight into lens.
- **Tool routing:** Use **Soul Cinema** (cheap single batches) only to brainstorm an unexplored face, **Nano Banana Pro** or **Seedream 5.0/5.5** as the balanced default, or **GPT Image** when ultra-tight chest-up iris/lash detail is needed.

### Station 1 — Permanent Additions & Identity Firewall
Whenever changing hair, scars, or facial piercings on a locked face, include a verbatim **Identity Firewall**:
> `Everything about this person other than [exact change] remains 100% identical to the attached reference: identical head shape, bone structure, jawline, cheekbones, eye shape/spacing/iris color, brows, nose, lips, ears, skin tone, and every existing landmark. Only [exact change] changes.`

Version locks cleanly (`lock-v1`, `lock-v2-buzzcut`).

### Station 2 — Direct Outfit Build (& Invisible Mannequin Rescue)
- Propose the full outfit in plain text first (garments, fabrics, layering, closures, footwear, accessories) and wait for approval before generating the prompt.
- Generate directly onto the locked character in a tall vertical full-body frame (including shoes).
- **Rescue pass only:** If one complex garment simplifies into a generic shape, generate *only that single piece* on an **invisible 3D body** (full worn volume and drape, dark hollow interior openings, zero mannequin stand, zero skin/anatomy), then combine it with the face lock.

### Station 4 — The 3-Panel Orthographic Sheet (Default)
Stick to **3 panels** by default (6-panel grids starve facial pixels; only run 3x2 if explicitly requested):
1. **LEFT PANEL — Full-Body Front (Headless):** Removes the head so video models read exact shoulder seams, drape, and body proportions cleanly. Maintain **full headroom** above the shoulders so figure scale matches the center panel.
2. **CENTER PANEL — Full-Body Rear (Head Attached):** Complete back view showing hair fall, back seams, hem, and footwear heels.
3. **RIGHT PANEL — Tight Chest-Up Face:** Crown to collarbones, face filling the panel at maximum detail.

### Strict Dead-On Orientation Lock
Because Station 2 outfit photos are usually angled 15–30°, every sheet panel must explicitly override pose rotation:
- **Front:** Shoulders and hips dead-square and level to lens, feet parallel pointing straight forward, weight even on both feet — zero 3/4 turn, zero contrapposto, zero hip cock.
- **Rear:** Spine centered, dead-on directly from behind, feet parallel, zero over-the-shoulder glance.
- **Face:** Head squared and level, both ears equally visible, nose centered, eyes directly to lens, closed relaxed lips.

### Neckline Test for the Headless Front Panel
Choose the headless cut by collar geometry:
- **Variant A — Ghost Mannequin Hollow** (turtleneck, hoodie, jacket collar, crew neck, zipped collar, high tank): Zero head, zero neck, zero hair; name the exact collar (`ribbed crew collar`) holding its 3D ring shape with a clean empty dark hollow inside.
- **Variant B — Clean Sculptural Neck Cut** (strapless, spaghetti straps, deep V/square/scoop neckline): Zero head and zero hair; short neck rises cleanly from shoulders and ends in a crisp flat horizontal dress-form edge at the base of the throat (zero blur, zero anatomy, zero blood).

**Mandatory Skin-Tone Lock:** State explicitly that skin tone is identical in hue and brightness across face, arms, hands, and back in all three panels (prevents the common rear-panel darkening bug).

## 4. Universal Delivery Rules
- Plain-text pre-prompt check on every new character, outfit, or station; direct full-prompt code blocks on tweaks.
- Zero character names, zero aspect ratios, zero `@image` placeholders (refer in prose: `the attached character reference`), zero separate negative prompt blocks, zero printed text/labels on the sheet.
- Deliver: bolded title with model & framing -> numbered attach list with what each image governs -> one fenced English code block.

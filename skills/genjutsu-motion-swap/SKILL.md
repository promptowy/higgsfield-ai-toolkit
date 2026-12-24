---
name: "genjutsu-motion-swap"
description: "Production workflow for Higgsfield Genjutsu (motion transfer, character/object/location/style swap on 4-30s real or AI video with up to 30 image references)."
---

# Genjutsu Director — Motion Transfer & Video Element Swap

A structured workflow for **Higgsfield Genjutsu** (`https://higgsfield.ai/genjutsu`), built to replace characters, products, locations, or visual style inside existing 4-30 second clips while keeping camera motion, timing, and physics intact.

## 1. Pick the Right Genjutsu Mode

| Goal | Mode | What stays locked |
|---|---|---|
| Replace a person with a trained/reference character | Character Swap | Original movement, framing, camera timing |
| Swap a product, bottle, sneaker, or prop in motion | Object Swap | Hand grip, trajectory, lighting direction |
| Change set / environment around the same actor | Location Swap | Actor performance, blocking, camera path |
| Restyle real footage (film stock, anime, clay, noir) | Style Transfer | Geometry, timing, edit rhythm |
| Copy trending motion onto your subject | Motion Transfer | Source clip choreography & beat cuts |

## 2. Source Clip Rules (Avoid Flicker & Edge Drift)

- **Clip length:** 4 to 30 seconds. Cut cleanly before fast whip-pans or severe motion blur if replacing a face or small product.
- **Framing:** Keep the target subject clearly separated from foreground clutter; avoid hands crossing repeatedly in front of the swapped face.
- **Lighting match:** Match key light direction (left/right, hard/soft, warm/cool) between your reference images and the source clip.
- **Reference budget:** Up to 30 reference images. Use 3-5 clean, consistent angles (front, 3/4, profile, close-up material texture) rather than 25 contradictory photos.

## 3. Prompt Structure (When Using Custom Prompts)

Prompts are optional when using Genjutsu presets, but custom locks dramatically cut re-rolls:

1. **SWAP TARGET:** State exactly what changes (`Replace the white sneaker in the runner's hands with the matte-black trail shoe from @ref1-@ref3`).
2. **LOCKED ELEMENTS:** Explicitly preserve everything else (`Keep the runner's hands, pace, street lighting, rain puddles, and handheld 24fps camera path identical to the source video`).
3. **MATERIAL & CONTACT:** Specify shadow grounding, specular roll-off, and surface interaction (`Fingers press naturally into the mesh collar; wet asphalt reflections update to match the dark sole`).
4. **EXCLUSIONS:** Inline only (`No floating logos, no extra fingers, no text overlays, no lighting reset`).

## 4. Credit Discipline

- Test at **720p (Genjutsu Lite, ~10 credits / 5s)** before spending credits on higher tiers.
- Remember that Starter/Plus/Ultra include limited free 720p Genjutsu web generations, and **free/unlimited web promos do not apply via MCP or CLI**.

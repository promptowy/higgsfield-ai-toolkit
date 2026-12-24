---
name: "speaking-character-element"
description: "Step-by-step builder for two-panel speaking video character reference Elements in Seedance 2.5 on Higgsfield. Locks face, outfit, voice, and acting range in one reusable clip using multilingual phonetic pangrams (EN/PL/DE/ES/FR), ElevenLabs v4 audio tags, whole-second black-frame video tracks, prop-scale references, and honest non-English lip-sync fallbacks."
---

# Speaking Character Element — 2-Panel Look, Voice & Acting Lock

A complete speaking-reference pipeline by Piotr Olszewski (promptowy.com). Instead of fighting voice drift across dozens of scenes, build **one reusable two-panel Seedance 2.5 video clip** (5–15 seconds on a flat 18% neutral gray field) and save it as a **Higgsfield Element**. From that point on, one Element handle locks your actor's face, wardrobe, voice timbre, and emotional delivery together.

- **Left panel:** Hard-cut montage of full-body turns (front -> rear -> profile back to front) plus tight inserts of outfit details. Face stays neutral and mouth stays **completely closed**.
- **Right panel:** One unbroken close-up (`18° / 120mm` lens) speaking a **phonetic pangram** aloud to your attached voice track while turning the head naturally ±15–20° across emotional beats so the model learns bone structure and acting range from every angle.

## 1. Eight-Stage Build Pipeline

Guide the user stage by stage (skip any step they already completed):

1. **Language & Phonetic Pangram:** Pick the spoken language. A *phonetic* pangram covers every spoken phoneme (not just alphabet letters) with dense **bilabial closed-lip consonants (`p, b, m`)** that force crisp, readable lip seals, clocking **8–15 seconds**.
   - **English:** `The beige hue on the waters of the loch impressed all, including the French queen, before she heard that symphony again, just as young Arthur wanted.`
   - **Polish (starter — verify playback):** `Pójdźże, kiń tę chmurność w głąb flaszy. Babcia z małym bąblem pije ciepłe mleko, cicho szepcząc w mroku. Ej, czy żubr znów gryzie żółtą gruszkę?! Dobra, spokój, idziemy.`
   - **Other languages (DE / ES / FR / JP / etc.):** Map the language's phoneme inventory (diphthongs, nasals, final consonants, bilabials), write 2–4 natural sayable sentences, display a sound coverage table, and recommend a quick native-ear check.
   Lock the pangram text once per language — only the emotion tags change between cast members.

2. **Personality, Emotion Tags & Voice Design:** Ask for 2–3 personality traits (e.g., *cool & dry*, *warm & open*, *chaotic & sharp*).
   - Add **one square-bracket audio tag per clause** for **ElevenLabs v4** (or any tag-capable TTS model). Never stack multiple tags on one clause.
   - Cover a full emotional arc in one take: neutral/curious -> playful/light laugh -> quiet/whisper -> surprise/gasp -> raised/firm -> sigh/settle, tuned to the character's temperament.
   - Write a paste-ready **Voice Design description** (age register, pitch, texture, pace, accent, `"recorded close in a quiet room"`). Ensure every cast member gets a clearly distinct pitch and pace.

3. **Generate & Pick the Best Audio Take:** Run the tagged pangram in ElevenLabs v4, generate multiple takes, reject any mispronunciation or flat emotion, confirm duration lands cleanly between **5 and 15 seconds**, and download.

4. **Convert Audio to Whole-Second Black-Frame Video:** Seedance 2.5 synchronizes far more accurately to an attached **video** track than an audio-only file.
   - Drop the audio onto a solid black background in any editor (CapCut, Premiere, Resolve, ffmpeg), starting at `0.0s`.
   - Trim sequence to an **exact whole number of seconds** (round UP if rounding down clips the final syllable).
   - Export as **720p MP4 (H.264)**. Record exact runtime `T` in seconds.

5. **3-Panel Character Sheet:** Attach a clean flat-gray 3-panel sheet (built via `character-sheet-foundry`) plus optional canonical face lock.

6. **Acting & Timing Intake:** Confirm exact runtime `T`, exact tagged pangram used, and how the character's head moves by personality:
   - *Cool / controlled:* minimal deliberate turns, long holds, one sharp snap on the peak
   - *Warm / open:* generous fluid turns, slight lean in
   - *Timid / soft:* gentle hesitant drifts, brief downward glances
   - *Tough / intense:* chin slightly lowered, heavy direct turns, forward push on the loud beat
   - *Bratty / kinetic:* quick rhythmic sways, snappy turns on exclamations

7. **Generate the Two-Panel Seedance 2.5 Prompt:**
   - **Total runtime:** Exact `T` seconds matching `@video1`.
   - **Right panel:** 1 unbroken shot for all `T` seconds, `18° (120mm)` tight close-up.
   - **Left panel:** `n = min(7, floor(T / 2))` hard-cut shots inside the left panel only (`shots 2..n` = 2s each; `shot 1` = `T - 2*(n-1)`s). Order: full-body turn -> rear -> right profile returning front -> tight outfit inserts (`84° / 24mm` full body, `12° / 180mm` inserts).
   - **Critical blocks (in order):**
     1. `NO ON-SCREEN TEXT — CRITICAL` (zero subtitles, zero foreign characters, zero overlays)
     2. `THE SPEECH IS THE PRIMARY SUBJECT — CRITICAL` (verbatim pangram text without tags; explicitly list every word carrying `p/b/m` bilabial lip seals and demand full jaw opening on sustained vowels)
     3. `THE HEAD TURN AND UNOBSTRUCTED MOUTH — CRITICAL` (beat-by-beat head path staying within ±15–20° of front; zero hair, hand, or collar crossing the lips)
     4. `TWO INDEPENDENT PANELS — CRITICAL` (continuous flat 18% neutral gray field, thin straight seam; cuts occur inside LEFT panel only; RIGHT panel never cuts or resets; LEFT panel mouth stays strictly closed; panels never mirror or sync)
   - **Camera & Light:** Locked-off tripod (`0°`), completely shadowless soft diffused frontal studio light on an even 18% gray field, zero floor shadow.
   - **Audio Lock:** `@video1 is the sole and complete audio source. Generate no additional audio of any kind.`
   - **After Render:** Save the finished clip as a **Higgsfield Element** and tell your director skill it is a speaking video reference Element.

8. **Optional Prop-Scale Reference:** For recurring items (weapon, phone, bag, tool), build a second silent two-panel gray clip: left panel = full-body carrying/holding/back-view sling; right panel = slow medium close-up turning the item against the torso. Always state size in cm **and relative to body anatomy** (`55cm, reaching from palm to elbow`). Keep weapon poses neutral/display-only to avoid moderation flags.

## 2. Honest Non-English Lip-Sync Protocol (PL / FR / Suno Vocals)

Native Seedance speech generation works best in English and natively supported languages. For **Polish or multilingual songs/dialogues** where native mouth sync falls short:
1. Generate clean visual footage in Seedance 2.5 (MCU or closer, unobstructed face, static or slow dolly, natural open-mouth performance without printed lyrics).
2. Run dedicated **audio-driven lip-sync** on the isolated vocal stem (`InfiniteTalk V2V` locally, `sync.so lipsync-2-pro`, `MiniMax H3`, or `Seedance 2.5 Talking Avatar` for static front-facing portraits up to 120s).
3. Lay the single master audio mix in final assembly and verify sync within ±2 frames.

# Higgsfield AI Production Toolkit — 8 AI Video Skills, Genjutsu & Credit Cost CLI

> **Disclosure:** Unofficial community toolkit & open-source prompt engineering library (not affiliated with Higgsfield AI). Links to `higgsfield.ai` below include affiliate referral parameters (`?fpr=promptowy`), which support maintaining these skills and daily pricing snapshots at no extra cost to you.

**Languages:** [English](README.md) · [한국어 (Korean)](docs/ko.md) · [日本語 (Japanese)](docs/ja.md) · [Deutsch](docs/de.md) · [Português (BR)](docs/pt-br.md) · [Español](docs/es.md) · [Français](docs/fr.md) · [Türkçe](docs/tr.md) · [Polski](docs/pl.md)

Production-tested **Claude / Codex / Cursor skills**, **Genjutsu motion-swap workflows**, **Virality Predictor checklists**, and a **zero-dependency Python CLI credit calculator** synced daily against official `higgsfield.ai/pricing.md`.

---

## Quick Links to Official Higgsfield Tools & Docs

| Tool / Guide | Direct Official Page (Affiliate Link) | Best Use Case |
|---|---|---|
| **Higgsfield Pricing & Plans** | [Open Official Pricing](https://higgsfield.ai/pricing?fpr=promptowy&fp_sid=gh-tk-en-pricing) | Compare Starter ($19), Plus ($59 / $30 yr), Ultra |
| **Higgsfield Genjutsu** | [Open Genjutsu](https://higgsfield.ai/genjutsu?fpr=promptowy&fp_sid=gh-tk-en-genjutsu) · [Help Center](https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-genjutsu?fpr=promptowy&fp_sid=gh-tk-en-genjutsu-hc) | Swap characters, products, sets, or motion on 4–30s video |
| **Virality Predictor** | [Open Virality Predictor](https://higgsfield.ai/apps/virality-predictor?fpr=promptowy&fp_sid=gh-tk-en-viral) | Score hook rate, hold rate & attention heatmap on <15s clips |
| **Face Swap (Image & Video)** | [Open Face Swap](https://higgsfield.ai/apps/face-swap?fpr=promptowy&fp_sid=gh-tk-en-faceswap) | 2-credit photo swap & single-face video swap |
| **Higgsfield MCP (Claude / ChatGPT)** | [Open MCP Setup](https://higgsfield.ai/mcp?fpr=promptowy&fp_sid=gh-tk-en-mcp) · [MCP Help Center](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp?fpr=promptowy&fp_sid=gh-tk-en-mcp-hc) | Run 35+ models inside Claude, ChatGPT, Cursor or Codex |
| **Cinema Studio 4.0 & Soul** | [Cinema Studio Guide](https://higgsfield.ai/creator-hub/help-center/tools/how-do-i-use-cinema-studio?fpr=promptowy&fp_sid=gh-tk-en-cinema) · [Soul](https://higgsfield.ai/soul?fpr=promptowy&fp_sid=gh-tk-en-soul) | Up to 30s multi-shot directing & consistent character identity |
| **How Credits & Unlimited Work** | [Credits Rules](https://higgsfield.ai/creator-hub/help-center/credits/how-credits-work?fpr=promptowy&fp_sid=gh-tk-en-credits) · [Unlimited Rules](https://higgsfield.ai/creator-hub/help-center/credits/what-are-unlimited-models-and-which-plans-include-them?fpr=promptowy&fp_sid=gh-tk-en-unlim) | Avoid burning paid credits via MCP/CLI/Canvas |
| **Free Plan & Cancellation** | [Free Plan Limits](https://higgsfield.ai/creator-hub/help-center/plans/what-does-the-free-plan-include?fpr=promptowy&fp_sid=gh-tk-en-free) · [Cancel Guide](https://higgsfield.ai/creator-hub/help-center/refunds/how-do-i-cancel-my-subscription?fpr=promptowy&fp_sid=gh-tk-en-cancel) | Verify monthly credit expiry & subscription settings |

---

## Included 8 Production Skills (`skills/`)

Drop any folder into `~/.claude/skills/`, `~/.agents/skills/`, or zip it for Claude Desktop (**Settings -> Customize -> Skills -> + Add**):

1. **`skills/scene-director-seedance/`** — Seedance 2.0 / 2.5 multi-shot cinema engine (FOV-degree optics, 3-pass verbatim dialogue lock, seamless Video Extensions, Blender 3D blockout handoff).
2. **`skills/vfx-director-happywan/`** — HappyWan 45-second VFX & action director (4-tier VFX escalation, literal-word audit, failure checklist).
3. **`skills/genjutsu-motion-swap/`** — **Higgsfield Genjutsu** character, object, location, style & motion transfer rules for 4–30s clips (up to 30 references).
4. **`skills/crowd-broll-magi2/`** — Dense crowd, architecture & 1080p B-roll staging for MAGI-2.
5. **`skills/character-sheet-foundry/`** — Flat 18% neutral-gray orthographic 3-panel character sheets for zero identity drift.
6. **`skills/speaking-character-element/`** — 2-panel speaking video Elements locking face, voice, and acting in one reusable handle.
7. **`skills/location-plate-dp/`** — Consistent empty set plates (Nano Banana Pro / Seedream) before inserting cast.
8. **`skills/motion-bible-post-pro/`** — Motion choreography, Continuity Bible & -14 LUFS post-production checklist.

---

## Real Cost Per 5-Second Clip (CLI Calculator)

Run locally (Python 3.9+, zero dependencies):

```bash
python tools/hf_cost.py --plan plus --billing regular-monthly --clips 20 --reroll 2.0
python tools/hf_cost.py --plan plus --billing annual --model seedance-2.6-1080p --clips 15
```

### Snapshot from Official `pricing.md` (Regular Plus: $59/mo = 1,200 credits = $0.0492/cr)

| Model (5-second clip / image) | Credits | Regular Plus ($) | Annual Plus ($30/mo) | Starter ($19/mo)? |
|---|---:|---:|---:|---|
| Wan 3.0 (720p, 5s) | 7.5 | $0.37 | $0.19 | Yes |
| Kling 4.0 Flash (720p, 5s) | 7.5 | $0.37 | $0.19 | Yes |
| Genjutsu Lite (720p, 5s) | 10.0 | $0.49 | $0.25 | Yes |
| Kling 4.0 (1080p, 5s) | 18.75 | $0.92 | $0.47 | Yes |
| Seedance 2.5 Flash (720p, 5s) | 25.0 | $1.23 | $0.63 | No |
| Seedance 2.6 (720p, 5s) | 35.0 | $1.72 | $0.88 | No |
| Seedance 2.6 (1080p, 5s) | 80.0 | $3.93 | $2.00 | No |
| Seedance 2.6 (4K, 5s) | 140.0 | $6.88 | $3.50 | No |
| Face Swap (Photo) | 2.0 | $0.10 | $0.05 | Yes |

> **Important rule (official docs):** Unlimited & free web generations work **only on higgsfield.ai in a browser** — never through MCP, CLI, Canvas, or Supercomputer. See [official Unlimited rules](https://higgsfield.ai/creator-hub/help-center/credits/what-are-unlimited-models-and-which-plans-include-them?fpr=promptowy&fp_sid=gh-tk-en-rule) and the full auto-updated [CATALOG.md](CATALOG.md).

## Related Open-Source Guide
- Looking for Claude Code / Cursor / ChatGPT MCP setup configs? See [`higgsfield-mcp-quickstart`](https://github.com/promptowy/higgsfield-mcp-quickstart).

## License
MIT License.

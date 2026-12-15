# AI Photo Critique Rubric (5-Axis Vision LLM Framework)

[![Live Demo](https://img.shields.io/badge/Live%20Demo-SwipeLumi%20Photo%20Critique-C0624A?style=flat-square)](https://swipelumi.com/tools/photo-critique/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](./LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/CLI-Python%203%20Zero--Dep-green?style=flat-square)](#validate-and-format-critique-json)

A structured **5-axis photography evaluation rubric (0–100)**, JSON schema, and single-pass multi-voice prompt template for Vision LLMs (GPT-4o, Gemini, Claude). Designed to turn vague *"nice photo 8/10"* LLM feedback into actionable, repeatable diagnostics for travel, street, and portrait shots.

> **Try it live (no sign-up, 3 free critiques/day):** [SwipeLumi Free AI Photo Critique](https://swipelumi.com/tools/photo-critique/) — powered by this 5-axis scoring model, with one-click handoff into [AI Photo Rescue](https://swipelumi.com/tools/photo-rescue/) (group-photo subject lock & crowd removal) and [AI 4K Photo Enhancer](https://swipelumi.com/tools/photo-enhance/).

---

## Why 5 Axes Instead of a Single 1–10 Score?

Asking a multimodal model *"rate my photo out of 10"* almost always clusters around `7/10` or `8/10` with generic praise. Splitting evaluation into **five concrete technical dimensions (20 points each)** forces the model to diagnose *what* actually holds a frame back—and whether a shot needs a simple straighten/crop or a full rescue:

| Axis | Key | Score | What It Evaluates |
| :--- | :--- | :---: | :--- |
| **1. Horizon & Geometry** | `horizon_geometry` | 0–20 | Tilted skylines, leaning verticals, awkward perspective distortion |
| **2. Composition Balance** | `composition_balance` | 0–20 | Subject placement, leading lines, edge breathing room, focal hierarchy |
| **3. Scene Cleanliness** | `scene_cleanliness` | 0–20 | Background photobombers, stray trash/wires, awkward limb crops at edges |
| **4. Lighting & Tone** | `lighting_tone` | 0–20 | Backlit faces, crushed shadows, blown-out skies, white-balance casts |
| **5. Overall Polish** | `overall_polish` | 0–20 | Focus sharpness, micro-contrast, color harmony, finished visual cohesion |

### Grade Tiers

| Total Score | Grade | Recommended Action |
| :---: | :---: | :--- |
| `92–100` | **S+** | Archival keeper — avoid heavy re-editing |
| `85–91` | **S** | Ready to publish; optional subtle polish only |
| `75–84` | **A** | Strong shot — usually 1 quick fix away (horizon or edge cleanup) |
| `65–74` | **B** | Rescuable — fix distractions, backlighting, or soft focus |
| `50–64` | **C** | Weak execution — consider rescuing only if the memory is irreplaceable |
| `0–49` | **D** | Candidate for batch cleanup / delete tray |

---

## Single-Pass Multi-Voice Design (Zero Extra Quota on Tone Toggle)

Instead of calling your VLM three separate times when users toggle feedback styles, ask for all three voices inside one structured JSON response and cache it:

- **`editorial`**: Constructive magazine-editor breakdown with concrete crop/lighting steps
- **`roast`**: Sharp, brutally honest photography humor (never personal insults—strictly craft-focused)
- **`praise`**: Encouraging highlight reel pointing out what worked well

See [`prompts/system-prompt.md`](./prompts/system-prompt.md) for the full reusable prompt and [`rubric/five-axis-rubric.json`](./rubric/five-axis-rubric.json) for the machine-readable rubric spec.

---

## Validate and Format Critique JSON

Run the zero-dependency Python 3 validator against any Vision LLM JSON response:

```bash
python3 scripts/validate_critique.py examples/sample-critique.json
```

It validates every axis range (`0–20`), verifies total score and upgrade ceiling bounds, computes the letter grade (`S+` to `D`), and prints a clean Markdown summary ready for CLI tools or web UIs.

---

## Related Tools by SwipeLumi

This rubric powers the browser photography workflow at **[SwipeLumi](https://swipelumi.com/)**:

- **[Free AI Photo Critique](https://swipelumi.com/tools/photo-critique/)** — 5-axis diagnostic score + 3 instant critic voices (Editorial / Roast / Praise), 3 free/day, no account needed
- **[AI Photo Rescue](https://swipelumi.com/tools/photo-rescue/)** — Interactive subject lock (keep up to 3 friends in group photos) while removing background tourists and fixing tilt/backlighting
- **[AI 4K Photo Enhancer](https://swipelumi.com/tools/photo-enhance/)** — Real-ESRGAN 2x/4x upscaling (up to 4096px) with toggleable GFPGAN portrait restoration
- **[SwipeLumi Mobile App (iOS & Android)](https://swipelumi.com/)** — 100% on-device swipe photo cleaner with 3-step accidental-delete protection

## License

MIT © [SwipeLumi](https://swipelumi.com/)

---

## Companion iPhone Cleanup Guides & Walkthrough

Built alongside the **SwipeLumi** 100% on-device photo organizer ([iOS App Store](https://apps.apple.com/us/app/id6843859964) · [Web Studio](https://swipelumi.com/tools/)):

- **Duplicate & Burst Cleanup Playbook (iOS 17–26 + Client-Side Storage Estimator):** [How to Delete Duplicate Photos on iPhone (2026)](https://swipelumi.com/blog/007-delete-duplicate-burst-photos-iphone/)
- **27-Second Live iOS Workflow Walkthrough:** [Watch on YouTube Shorts](https://youtube.com/shorts/9iQuRt-_1Xc)
- **4-Bucket Storage Recovery Guide:** [How to Free Up Space on iPhone (2026)](https://swipelumi.com/blog/020-iphone-storage-full-clean-screenshots-videos-safely/)
- **Japanese AI Photo Critique & Guides:** [無料 AI写真採点・写真評価サイト (/ja/tools/photo-critique/)](https://swipelumi.com/ja/tools/photo-critique/) · [AI写真採点で高得点を狙うコツ](https://swipelumi.com/blog/022-ai-photo-critique-score-tips-ja/)

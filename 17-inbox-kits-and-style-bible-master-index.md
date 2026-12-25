# Master Index — User Inbox Skill Kits, PDFs & Style Bible

> Complete verified audit of all resources placed in `docs/creative-training/inbox/` (nothing auto-installed globally; duplicate `motion-graphics-editor-skill (1).zip` noted).

---

## 1. Inventory & Key Takeaways

### A. `zack_d_films_style_bible.md.pdf` (7 pages, WhisperX-verified 4K analysis)
- **Camera:** Avoids static tripod cuts — uses wide-to-macro Bezier cranes (`0.0–2.3s`), **8–10 frame whip-pans (~0.30s)** to seamlessly swap poses/props/locations, OTS portal push-ins, top-down orbital tracking, and shallow DoF (`f/1.8–2.8`).
- **Character & Micro-Life:** Semi-realistic stylized humans, snappy pose-to-pose + overshoot, IK hand-to-prop constraints, exaggerated brows/mouth, subtle constant blinks/eye-darts/breathing.
- **2 Environments:**
  - *Mode A (Cyan Studio Cyclorama):* `#6BB9D3`, `#55B4D0`, `#40A4BF`, `#1F4B5D` (roughness `0.25–0.35`, soft reflections). Even 3D charts/cards stay inside the lit 3D room!
  - *Mode B (Focused Diorama):* Build only what the camera sees.
- **Signature 3D VFX:** 3D thought-bubble portals; translucent cyan Fresnel X-ray shell + `#FF3B30` red emissive pulse (3x); `#B042FF` purple/magenta rim highlight; glowing 3D floating counters.
- **Color & Render Recipe:** 45° key (`5000–5600K`, `1.5:1–2:1` key-to-fill), cool fill + rim, **AgX / Medium High Contrast**, Motion Blur **Shutter = `0.50`**.
- **Subtitles & VO:** Bottom-third (~78% down), 2–4 words (~4.2% frame height), crisp black outline; tight narration (~2.7–3.6 words/s, `-15.3 dBFS`).

### B. `Antigravity Master Setup Prompt.pdf` (5 pages)
- **Production `AGENTS.md` architecture:** Single shared rules file, global skills, intake-first (real logos/posters/footage only).
- **Staged motion doctrine:** Build visuals in visible stages on spoken word (`text → container → objects → labels`); **no prefilled cards**, **no pop/slam/stamp**; continuous camera feel.
- **9:16 Safe Zones:** `x 40–940, y 255–1295` (hard limit `y 200–1450`).
- **Sound rule:** Real sample packs only; separate SFX WAV + cue-sheet `.md` + mix preview; plain-text `[tags]` script for TTS.
- **Render/Cleanliness:** 1080p draft first (4K only after approval); NVENC encode test; keep max 1 rollback backup; delete scratch/test renders.
- **11 Referenced Repos:** `heygen-com/hyperframes`, `remotion-dev/skills`, `iamajmeena/pro-motion-editor-skill`, `feitangyuan/onetake`, `artemnovitckii/claude-animation-skills`, `greensock/gsap-skills`, `CloudAI-X/threejs-skills`, `pbakaus/impeccable`, `anthropics/skills`, `Jakeschincariol/youtube-agent-skill`, `taoufik123-collab/claude-watch`, plus `lucentiadigital/motion-skills` (`motion-design`).

### C. `AI Film Kit - ISRO film by Luv Sankhla.zip` (17 files, 0.11 MB)
- **9-Step Film Pipeline (11 modular skills):** `film-research` → `film-story` (write ending first!) → `3d-previs` + Director's Cut → `character-sheet` → `cinematic-frames` + `film-lut` (incl. `make_lut.py`!) → `film-voice` → `film-music` → `film-motion` → `film-edit` (orchestrated by `ai-film-director`).
- Includes `02 Prompts.md` and `03 The Cinematic Camera Guide.pdf`.

### D. `cinema-skill.zip` (12 files, 0.16 MB)
- **Golden Line:** *"agree on a picture first, build to that picture, prove it with one frame, then render."*
- **11 Recipe Files:** documentary, case-file series, astronaut/puppet, UI widgets, maps/data, product/brand, archive/history, worlds/metaphors + `blender-playbook.md`, `craft-and-techniques.md`, `rescue-guide.md`.
- **Hard-Earned House Rules:** Very low grain (let denoiser work); soft bloom/layered haze (never flat glow); never model hero humans/animals from scratch; design both sides of spinning cards; time 1 frame first & keep renders `<3 hrs`; check label edges at start/mid/end of orbits; slide pages off instead of flipping with resting objects.

### E. `motion-graphics-editor-skill.zip` (65 files, 2.12 MB — ready Remotion `4.0.537` system)
- **2 Mutually Exclusive Surfaces:** Dark Glass (`#070F1E`, **no `backdrop-filter`** for fast consistent CPU rendering!) ↔ Editorial Grid Paper (`#EFEDE9`, `108×108px` grid).
- **Zero-Latency Word Sync Tools:** `transcribe_fw.py`, `check_cues.py`, `sync_check.py`, `cut_points.py`, `stills.mjs`, plus `kit.tsx`, `kit16.tsx`, `kitRef.tsx` & 20 reference JPGs + mascot cutouts.
- **Golden Editorial Rules:** Balance every frame (use ghost card `₹ ?,???` while waiting for second phrase); never spoil punchlines early; new visual beat every 2–4s; `≤1.06` wide / `≤1.04` vertical cut-locked punch-ins; keep A-roll untouched.

### F. `the-ai-learning-edit-kit.zip` (140 files, **2.87 GB** — inspected without extracting!)
- **7 Hindi/Hinglish YouTube Skills:**
  - `tal-video-editor` (full workflow, 2 approval stops, `-14 LUFS`)
  - `tal-rough-cut` (Hinglish transcript + silence/retake cut plan)
  - `tal-style` (channel look & never-do rules)
  - `tal-timeline-edit` (continuous-camera cinematic timeline)
  - `tal-circle-pip` (smooth facecam → circle PiP glide)
  - `tal-captions` (cut-synced Roman Hinglish captions)
  - `tal-premiere-timeline` (exports importable **Premiere Pro XML**)
- **Assets inside (ready when extracted):** 19 reference frames (`styles_16x9/`), 10 motion clips, **24 original SFX**, free B-roll source links (`BROLL_SOURCES.md`).

### G. Newly Shared URLs
- **Google Doc (`gdoc_new`, 2.3 KB):** Santhosh Kumar's 5-step Documentary Collage Motion workflow (frame-by-frame → `/learn` → replicate → make *original* style → improve VO & SFX).
- **AbbyGraphy Blog:** Already extracted in [16-final-extraction-complete-gold.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/16-final-extraction-complete-gold.md).
- **JS-rendered SPAs (not readable via plain HTTP):** `stayingahead.com/*` (3 links) & `claude.ai/artifact/EAQxwnN3hosjfHcs6DSGC1` — note honestly that plain HTTP only saw the empty JS shell (528 / 57 bytes).

---

## 2. Optional Next Step (Requires User Approval)
Whenever you want, pick **which** kit(s) to actually install/wire into Antigravity skills (`~/.gemini/config/skills/`):
- Lightest & highest-impact pair first: **`motion-graphics-editor`** (2 MB) + **`cinema-skill`** (0.16 MB) + **`AI Film Kit`** (0.11 MB).
- Media pack (2.87 GB): Extract `the-ai-learning-edit-kit.zip` only if you want its 24 SFX + 19 ref frames + 10 motion clips on disk.
- Duplicate cleanup: `motion-graphics-editor-skill (1).zip` is byte-size identical (1,991,884 bytes) to `motion-graphics-editor-skill.zip` — safe to remove if you want.

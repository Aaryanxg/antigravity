# Reusable Video Style Guide Template (`notes/style-guide.md`)

> Synthesized from Tech Shutter (#19), Goretska AI REAS (#18), LABS (#02), and Dana Does AI (#04).
> Fill this out from **2–3 concrete reference videos** before writing `notes/plan.md` or rendering a single frame.

## 1. Color Palette (Exact Hex Codes)
- Background: `#______`
- Primary / Accent: `#______`
- Secondary: `#______`
- Text Primary / Highlight: `#______` / `#______`

## 2. Typography
- Headline Font / Weight / Size: `______`
- Body / Caption Font / Weight / Size: `______`
- Safe Zone (`9:16` / `16:9`): `______`

## 3. Motion, Easing & Rhythm
- Animation speed & easing curve (avoid linear!): `______`
- Transitions used (hard cuts % vs stylized): `______`
- How often a new visual beat appears: every `___` seconds (note where to **HOLD** for breath/emotion)

## 4. Sound & Music Pattern
- Dialogue / VO target: `-14 LUFS` (YouTube) / `-15 LUFS` (Reels)
- BGM mood & ducking level: `______`
- SFX triggers (whoosh, tick, hit) & **where silence drops**: `______`

## 5. Character & Scene Continuity (If AI/3D)
- Character sheets on **neutral GRAY studio background** (never pure white)
- Location reference sheet + previous clip's **last frame** linked for matching

## 6. Do NOT Copy (IP & Brand Safety)
- Logos / watermarks / channel branding: **strip completely**
- Exact script lines / unique character faces: **create original equivalents**

## 7. Human QC Checklist Before Publish
- [ ] Watch full rendered MP4 **with sound** (not just still frames)
- [ ] Run `video_qc_inspector.py --preset youtube|reels` → 0 warnings
- [ ] Check Draft 1 → Draft 2 fixes logged & backed up (`draft1_backup.mp4`)

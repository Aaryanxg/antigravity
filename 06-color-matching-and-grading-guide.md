# Color Matching, Grading & Skin-Tone Reference Guide

> Session 3 Playbook — Phase 4 (Practical Color Pipeline: Scopes → Match → Look)

---

## 1. Strict 5-Step Grading Order (Never Skip Step 1–3)

1. **Normalize (Input → Working → Rec.709):** Apply camera Log-to-Rec.709 CST, ACES (`OpenColorIO-Config-ACES`), or `AgX` (`EaryChow/Blender-AgX-Resolve`). Never grade raw Log with arbitrary contrast sliders first.
2. **Primary Exposure & Contrast:** Set black floor and highlight rolloff using **Waveform** / **False Color** — not monitor guesswork.
3. **White Balance & Shot Match:** Neutralize unintended color casts; match exposure, contrast, and saturation across wide/medium/close-up shots of the same scene.
4. **Skin-Tone Verification:** Isolate skin briefly and check the **Vectorscope Skin-Tone Line (I-Line, ~10–11 o'clock)**.
   - Drifting toward magenta/red = sunburned or overly rosy.
   - Drifting toward yellow-green = sickly or fluorescent tint.
   - **Deeper/melanin-rich skin rule:** Do NOT aggressively push orange saturation or lift shadows blindly — protect midtone luminance, keep rolloff soft, and let highlights carry natural warmth.
5. **Creative Look (Last, Subtle):** Apply 1 cohesive mood palette for the *whole scene*, not random LUTs per clip.

---

## 2. Genre & Mood Palette Cheat Sheet

| Story / Genre | Target Mood | Shadows / Highlights Tendency | Restraint Rule |
| :--- | :--- | :--- | :--- |
| **Luxury Real Estate** | Airy, aspirational, clean | Neutral-clean whites, gentle warmth on wood/gold | Avoid heavy teal/orange; keep walls neutral |
| **Documentary / Interview** | Honest, grounded, trustworthy | Natural skin, balanced contrast, mild warmth | Never over-stylize at expense of credibility |
| **Food Review** | Appetizing, fresh, tactile | Warm-neutral mids, crisp reds/ambers, clean highlights | Zero green/cyan cast on food or plates |
| **Travel / Golden Hour** | Nostalgic, cinematic, expansive | Soft golden highlights, cool subtle sky depth | Don't crush shadow detail in foliage |
| **Tech / Business** | Crisp, modern, confident | Clean neutrals, slight cool separation in background | Keep skin natural; avoid neon color clipping |
| **Personal Memory** | Warm, human, timeless | Gentle lifted blacks, slight warm midtone bias | Let natural imperfections stay intact |

---

## 3. Local FFmpeg Color Toolkit (Quick Reference)

- **Subtle warm/cool split (`colorbalance`):**
  `colorbalance=rs=-0.02:gs=0.00:bs=0.03:rm=0.02:gm=0.01:bm=-0.01:rh=0.02:gh=0.01:bh=-0.02`
- **Exposure/Contrast/Saturation tweak (`eq`):**
  `eq=contrast=1.06:brightness=0.01:saturation=1.08:gamma=1.00`
- **3D LUT application (`lut3d`):**
  `lut3d=path/to/look.cube:interp=tetrahedral`
- **Quick scope inspection (generate waveform + vectorscope preview):**
  `ffmpeg -i in.mp4 -vf "split[m][s];[s]vectorscope=mode=color2,scale=320:320[vs];[m][vs]overlay=10:10" -frames:v 1 scope_check.png`

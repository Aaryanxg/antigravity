# Phase 7 Portfolio Challenge Specs & Rubric

> Session 4 Playbook — Ready-to-execute real-footage challenges once footage is selected.
> No filler effects: every edit must pass **Story → Emotion → Rhythm → Restraint → Technical QC**.

---

## Challenge 1: 60–90s Documentary / Human Story Edit
- **Goal:** Make the viewer *care* about one person, craft, or place using cuts, pacing, and sound — zero gimmicky transitions.
- **Constraints:**
  - Open with an intriguing visual + audio hook (no title card before second 3).
  - Use at least **2 J-cuts** and **2 L-cuts**.
  - Include **1 deliberate hold (≥3s)** with zero cuts where emotion or environment speaks.
  - Natural color match across all shots (skin on vectorscope I-Line).
  - Audio normalized to **−14 LUFS** (`--preset youtube`), true peak ≤ **−1.0 dBTP**.

## Challenge 2: 30–45s Comedy / Meme / High-Retention Reel (9:16)
- **Goal:** Land 2–3 genuine laughs or pattern-interrupt payoffs without sensory overload.
- **Constraints:**
  - Exact-match hook inside seconds `0–3`.
  - Apply **1 Rule-of-Three subversion** + **1 silence drop** right before a punchline.
  - Kinetic ASS captions strictly inside 9:16 mobile safe zones (`MarginL=120`, `MarginR=300`, `Y=600–1200`).
  - ≤ 2 snap-zooms per joke beat; zero random meme SFX that fight dialogue.
  - Audio normalized to **−15 LUFS** (`--preset reels`), true peak ≤ **−1.0 dBTP**.

## Challenge 3: 30–60s Luxury / Brand Commercial Ad
- **Goal:** Premium trust, calm confidence, and AIDA conversion flow (e.g., real estate, cafe, product).
- **Constraints:**
  - Hero shot in first 2 seconds.
  - Smooth, cohesive pacing matching camera motion (gimbal/slider feel).
  - Clean neutral whites, restrained palette (zero heavy teal/orange clipping).
  - 3-layer subtle SFX (low weight + mid realism + high air) tucked under music/VO.
  - Pass `video_qc_inspector.py --preset youtube` (or `reels`) with **0 warnings**.

---

## 10-Point Scoring Rubric (Self-Critique After Each Edit)

| # | Criterion | Pass Threshold |
| :-: | :--- | :--- |
| 1 | Hook clarity (0–3s) | Clear promise or emotion immediately |
| 2 | Emotion & Story priority | Every cut serves Murch's top 2 rules |
| 3 | Restraint | Removed ≥3 unnecessary cuts/effects |
| 4 | Audio flow | Smooth J/L transitions, zero clicks/pops |
| 5 | Silence & contrast | At least 1 intentional breath/silence |
| 6 | Color continuity | Shots match; skin natural & balanced |
| 7 | Typography / Safe zones | Readable on phone; zero UI overlap |
| 8 | Format / Sync | CFR (no VFR drift), 48 kHz audio, `bt709` |
| 9 | Loudness QC | Within preset tolerance & true-peak ceiling |
| 10 | Honest critique | Logged 1 flaw + 1 fix for next session |

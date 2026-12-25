# Module 13 — Kinetic Typography & Motion Design Systems

> **Core truth:** Kinetic typography is **voice visualization**, not decoration. If the viewer can't read a line comfortably *twice*, or every word bounces equally loud, the motion failed.

---

## 1. Typographic Architecture Before Motion

| Rule | Practical Standard | Why It Matters |
| :--- | :--- | :--- |
| **Modular Type Scale** | Use `1.25` (Major Third) or `1.333` (Perfect Fourth) ratio across eyebrow / body / punchword / hero | Guarantees proportional harmony when elements scale dynamically |
| **Contrast Pair** | Heavy geometric Sans (`Inter` 700–800, tabular numerals) + Italic Serif (`EB Garamond` **1.3–1.6× larger**) for *one* emphasized word | *"Ready to **earn**"* — serif is lighter weight, so scaling it up balances optical weight |
| **Tracking** | All-caps eyebrows/titles: open tracking (`+0.1em` to `+0.3em`); lowercase fast captions: neutral/tight | All-caps breathes cinematically; lowercase preserves fast word-shape recognition |
| **Kerning** | Fix awkward letter pairs *before* converting to shapes or pre-comps | Large animated titles magnify bad kerning instantly |
| **Chunking** | **2–5 words** max per beat (never paragraph walls) | Keeps mobile reading friction near zero |
| **Mixed Hinglish** | Roman script for social captions (the way Indian audiences type on phones) | Instant readability & familiarity |

### Minimum Phone-Surviving Sizes (From Installed `motion-graphics-editor`)
- **Vertical (`1080×1920`):** body ≥ `34px`, titles `48–96px`, eyebrow `18–24px` (uppercase decorative only).
- **Wide (`1920×1080`):** body ≥ `32px`, titles `54–100px`, chips ≥ `24px`.

---

## 2. Variable Fonts & Programmatic Animation (`font-variation-settings`)

Animate `wght` (weight) and `wdth` (width) cleanly inside deterministic renderers (`Remotion` / `HyperFrames`):
- **Remotion (recommended for determinism):** Load with `@remotion/google-fonts` (`loadVariableFont()`) and drive `fontVariationSettings: '"wght" ${weight}, "wdth" ${width}'` via `useCurrentFrame()` + `interpolate(..., { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })`.
- **GSAP hybrid:** Drive a paused `gsap.timeline({ paused: true })` and call `.seek(frame / fps)` per frame so multi-threaded rendering stays frame-exact.
- **Avoid animating raw strings randomly:** Always clamp numeric ranges (`100–900` for `wght`) so fonts never hit unsupported axis values and flicker.

---

## 3. Motion Physics & Voice Sync Rules

Synthesized from live research + installed [`motion-graphics-editor/references/style-guide.md`](file:///C:/Users/aditt/.gemini/config/skills/motion-graphics-editor/references/style-guide.md):

- **Start 1 frame *before* the word** (`cue()`), never 200ms after (late text feels sluggish).
- **Pop objects** (badges, tiles, toasts, ticks): spring damping `9–13`, stiffness `170`, mass `0.7` (lower damping = bigger bounce = higher importance).
- **Blur-rise words:** opacity + `14px` upward rise + `blur 14→0` over ~`0.2s`.
- **Counters count *up to* the spoken word:** hide before moving (never sit at `₹0` waiting), use `tabular-nums`, land right on the number word.
- **No empty cards waiting:** Grow card height dynamically as rows arrive, or use dashed **ghost placeholders** so viewers see *how many* items are coming without reading ahead of the speaker.
- **Exits:** Hard cut on the speaker's cut; otherwise quick `0.18–0.22s` fade + blur. Nothing lingers past its sentence.
- **One accent per card:** Blue (`#1F6DD9` / `#5AB4FF`), green (`#3DD68C`), gold (`#F4C77A`), or red (`#DD4A52`) — if all shout together, nothing stands out.

---

## 4. Two-Surface Visual System & 9:16 Safe Zones

1. **Dark Glass (over footage):** `rgba(18,22,64,0.86)` + glowing border — reads over busy backgrounds and hides distracting lamps/hands.
2. **Paper (`#EFEDE9` + faint `108px` grid):** crisp dark ink (`#0D1625`) for diagrams, checklists, and split-screens. Never mix both surfaces inside one object.

### 9:16 (`1080×1920`) Safe Zone Guardrails
- **Top margin:** keep critical headers below `150–250px` (clears status bar/UI chrome).
- **Side margins:** `90px` left/right (max text width ≈ `900px`; wrap clean 2–4 word lines with explicit `<br />`).
- **Face/Chin/Neck:** **ZERO text or cards over the face, chin, or neck** — place `<Chest>` cards below the measured neckline.
- **Bottom safe zone:** keep critical text/CTAs clear of bottom `~380–450px` (Reels/Shorts captions & buttons).
- **Contrast backup:** Add subtle dark text-shadow (`0 4px 20px rgba(0,0,0,0.7)`) whenever type floats over moving footage.

---

## 5. Spoken Idea → Reusable Motion Object (Quick Map)

| Spoken Phrase | Best Motion Object (Instead of Plain Subtitles) |
| :--- | :--- |
| *"First A, then B, then C"* | Numbered step cards / roadmap rail with ghost rows ticking green |
| *"₹X earned / first sale"* | White notification toast + gold coin + `tabular-nums` counter landing on word |
| *"No X, no Y"* | Icon/label + red `✗` stamp + animated strike-through bar |
| *"In 30 days"* | 30-dot grid filling 1→30, final dot turning green |
| *"Set up once"* | Toggle flipping ON + gold `1×` badge |
| *"Comment WORD"* | Mini comment bar typing keyword + send icon + follow pill |

---

## Sources Verified
- Kinetic typography modular scale, tracking/kerning, two-second readability & easing ([Delta4](https://delta4.io/), [Layerproof](https://layerproof.app/), [Playyy](https://playyy.ai/), [Nexacuts](https://nexacuts.com/), [Vertex Art](https://vertex.art/) — via live web search)
- Variable fonts in Remotion/GSAP & 9:16 social safe zones ([Remotion Docs](https://remotion.dev/), [GSAP](https://gsap.com/), [Crepal](https://crepal.ai/), [Orson Lord](https://orsonlord.com/) — via live web search)
- Installed local skill: [`motion-graphics-editor/references/style-guide.md`](file:///C:/Users/aditt/.gemini/config/skills/motion-graphics-editor/references/style-guide.md) & [`scene-patterns.md`](file:///C:/Users/aditt/.gemini/config/skills/motion-graphics-editor/references/scene-patterns.md)

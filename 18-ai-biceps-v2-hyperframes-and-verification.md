# AI Biceps v2 Master Edition — HyperFrames + Safety & Verification Guide

> Distilled from the full 14-page **AI Biceps v2 Master Edition** HTML and the **25 Real Things People Did With Claude** verification guide pasted by the user.

---

## 1. Strict Security & Safe Setup Doctrine
- **Never run blind installers:** No `curl | sh`, `irm | iex`, `setup.py`, or `--cookies-from-browser`.
- **Quarantine & scan GitHub `.md` skills first** (scan for prompt injections / pipe-to-shell; specifically **SKIP `skills/rea-video/references/chatcut.md`**).
- **Recommended Safe Stack (8 skills + 2 CLIs):**
  - CLIs: `yt-dlp` (480p max ref analysis), `hyperframes@0.10.50` (`--ignore-scripts` + `hyperframes telemetry disable`).
  - Skills: `shot-director` (MIT), `rea-video` (Apache-2.0, skip `chatcut.md`), and 6 core `heygen-com/hyperframes` skills (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `reverse-any-video`, `style-sampling`, `remotion-to-hyperframes`).
  - Skip heavy/unofficial: `claude-video` (`watch`), `flow-mcp` (unofficial CDP), `threejs-skills` (if staying lightweight 2D).
- **Record provenance:** Save `SOURCE.md` inside each installed skill folder (repo URL, license, commit SHA, date, SHA-256 hashes).
- **Ask-Before-Sending & Fact-Check Rules (from "25 real things" doc):**
  - Always ask user confirmation before sending emails/messages/forms or spending money.
  - **3 Checks Before Trusting Any Viral Claim / Story:** (1) Primary post by the actual creator, (2) Real proof (receipt, code, working video), (3) Confirm which AI model actually made it.

---

## 2. The 60 / 30 / 10 Brand Token Presets

| Token | Vox Editorial (Paper) | Bloomberg Terminal (Dark) | Verge Electric (Tech) |
| :--- | :--- | :--- | :--- |
| **Stage (60%)** | `#F4F0E8` Paper | `#0F1419` Slate | `#0B0C10` Obsidian |
| **Main (30%)** | `#181818` Ink | `#2EC4B6` Mint | `#38F9D7` Electric |
| **Accent (10%)** | `#F5C518` Marker | `#F4A261` Amber | `#FF5E7E` Coral |
| **Headlines** | Space Grotesk Bold | Plus Jakarta Sans | Archivo Black |
| **Body / Pills** | Source Serif · Mono | Inter · JetBrains Mono | DM Sans · Mono |

---

## 3. Seven Reusable Production Blueprints (`T1`–`T7`)

| ID | Template | Format | Signature Craft Moves |
| :-: | :--- | :---: | :--- |
| **T1** | **Idea to Viral Short (30s)** | 16:9 | Paper-plane unfold, SVG soundwave + `#F5C518` sweep, 12fps jitter, whip wipe, 0→100% meter |
| **T2** | **Data Centers & Water (32s)** | 16:9 / 9:16 | Warm newsprint cutouts, qualitative SVG chart (mark `[TO VERIFY]` — never fake numbers!), `stroke-dashoffset` flow |
| **T3** | **Same Hook, Two Worlds (20s)** | 16:9 | Split screen: flat linear 30fps corporate slide vs `<feTurbulence>` riso grain + `-2.5°` tilt + **quantized 12–15fps "on twos" wobble** (NO `Date.now()`!) |
| **T4** | **Where Your Prompt Travels (25s)** | 16:9 | Pure inline SVG map, subsea glowing arcs (`stroke-dashoffset`), 1.2s read hold per pin, label `ILLUSTRATIVE ROUTE` |
| **T5** | **3 AI Myths Busted (20s)** | 16:9 | Faint 12-col Swiss grid, ±2° tilt cards, SVG slash strike-through on coral `MYTH` → mint `REALITY`, CSS vars (`data-var-text`) |
| **T6** | **Why AI Hallucinates (25s)** | 9:16 | Cream notebook + masking-tape sticky notes, ±3° tilts, red pen circle draw-on, strict 80% safe box |
| **T7** | **One Edit, Two Engines (20s)** | 16:9 | Honest HyperFrames (Apache-2.0) vs Remotion (free ≤3 people) head-to-head; never run both preview servers simultaneously |

---

## 4. Fast Troubleshooting & Publish Checklist
- **Render freezes / low RAM:** Close extra Chrome tabs; never run Remotion + HyperFrames studios together; render `--quality draft` before `delivery`.
- **Cheap slideshow look:** Apply **T3** — SVG paper/film grain, faint grid, angled shadows, 12–15fps stepped wobble, snap eases (`back.out(1.4)` / `power3.out`).
- **Black Frame 0 thumbnail:** Composed headline + hero visual visible at `t = 0.0`.
- **Wrong exported font:** Bundle `.woff2` files in `assets/fonts/` with `@font-face`.
- **Privacy & Honesty:** Hide emails/paths/API keys in screen recordings; label mockups `DEMO MOCKUP` / `ILLUSTRATION`; verify licenses for all media/SFX/fonts.

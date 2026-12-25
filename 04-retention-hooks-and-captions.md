# Retention Hooks, Pattern Interrupts & Vertical Captions

> Session 2 Playbook — Phases 2, 3 & 5 (Psychology, Short-Form Structure, ASS Kinetic Typography)

---

## 1. First 3 Seconds: Hook Anatomy

Viewers decide stay-or-scroll in **400 ms to 3 seconds**. Zero greetings ("Hey guys, welcome back") or long logo animations.

1. **Exact-Match Proof:** Immediately confirm what the title/thumbnail promised with visual or spoken proof.
2. **Result / Stakes First:** Start in the middle of conflict or show the surprising end result before the backstory.
3. **Curiosity Gap:** Raise an unspoken question the viewer's brain feels compelled to resolve.

---

## 2. Pattern Interrupts (Resetting Attention)

When visuals, framing, or vocal cadence stay constant, brains slip into autopilot. Reset deliberately before boredom hits:

- **Visual Interrupts:** Hard cut, subtle punch-in/out, B-roll cut, screen insert, crisp text callout.
- **Audio Interrupts:** Targeted SFX (whoosh, riser, hit), sudden drop to **total silence** right before a reveal, or vocal energy shift.
- **Conceptual Interrupts:** Abrupt pivot, unexpected analogy, or format shift.

---

## 3. Open Loops & Pacing Wave

- **Open Loops (Zeigarnik Effect):** Promise a payoff early (*"One of these three broke completely..."*), deliver context, then close the loop later.
  - *Macro-loop:* Overall video promise.
  - *Micro-loops:* Sub-section curiosity hooks every few minutes.
- **Fast–Slow–Fast Wave (Not Constant Speed):**
  - *Tension (Fast):* Tight cuts, rising audio, action or setup.
  - *Release (Slow):* Hold wide shot or key graphic so viewers can digest crucial facts or emotion.
  - *Payoff First, Short Goodbye:* Avoid drawn-out outros that leak remaining retention.

---

## 4. Vertical 9:16 Safe Zones (1080×1920 Cross-Platform)

Keep critical text/subtitles inside the universal safe zone so TikTok, Instagram Reels, and YouTube Shorts UI never clips them:

| Edge | Keep Clear | Reason |
| :--- | :---: | :--- |
| **Top** | `250–288 px` | Search bars, tabs, profile headers |
| **Bottom** | `650–672 px` | Handle, caption description, audio ticker |
| **Right** | `X ≥ 780–840 px` (leave `240–300 px`) | Like, Comment, Share, Remix button rail |
| **Left** | `0–120 px` | Breathing margin / edge crop safety |

- **Sweet spot:** Middle-lower band (`Y = 600–1200 px`), centered within ~56% width.

---

## 5. Typography, Readability & Kinetic Captions

- **Fonts:** Heavy clean sans-serifs with large x-height — `Montserrat Bold/Black`, `Roboto Bold`, `Helvetica Bold`, `Arial Black`. Avoid thin serifs/scripts (compression crushes thin strokes).
- **Size (1080p burn-in):** `44–54 px` depending on typeface.
- **Length:** `15–25 chars/line` or punchy `1–4 word` bursts.
- **Contrast:** Pure white or yellow active word + **3–5 px black outline** + subtle drop shadow (`BorderStyle=1`).
- **Speed limit:** Keep reading speed ≤ **17–20 CPS** (characters per second) and leave ≥ **83 ms (2 frames)** between cues to prevent flicker.
- **Consistency:** Pick ONE signature highlight animation; don't animate every line differently.

### Ready-to-Use ASS Template (9:16 Mobile Master)

```ini
[Script Info]
Title: Vertical Short-Form Master Style
ScriptType: v4.00+
Collisions: Normal
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Montserrat Black,48,&H00FFFFFF,&H0000FFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,120,300,450,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.00,0:00:02.50,Default,,0,0,0,,{\pos(540,1100)\c&H0000FFFF&}STOP{\c&H00FFFFFF&} scrolling this video!
```

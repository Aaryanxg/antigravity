# Deep Dive — Shot Director, Forensic Style Cloning & `rea-video`

> Extracted directly from the actual GitHub repos & public docs linked inside the 20 user videos:
> `AustinZ21/cinematic-skills`, `JuneYaooo/rea-video`, `bradautomates/claude-video`, `CloudAI-X/threejs-skills`, `workwithluvsankhla-commits/directors-cut-3d`, and Effecto Bhai's 22 KB workflow doc.

---

## 1. Core `shot-director` Rules (`AustinZ21/cinematic-skills`, MIT)

> *"An adjective makes the model guess. A camera instruction tells it what to do."*

### Before & After Prompting
- **Bad:** *"Make it cinematic, with premium camera work."*
- **Good:** *"Eye-level medium shot, locked off to start. She freezes on footsteps behind her. Slow push in from medium to close-up, steady speed, stops the moment her eyes lift. She stays in place. No zoom, no orbit."*

### Golden Rules of Directing Every Shot
1. **One main move per shot** (two max, joined by a trigger). Everything else is a cut.
2. **Seal every move:** Start frame → End frame → Speed → **What must NOT change** (without an end condition, "pan right" drifts forever).
3. **Never confuse Zoom vs Dolly:** Push/Dolly = physically moving through space (real parallax); Zoom = optical magnification. Opposite together = Dolly Zoom.
4. **Static first when unsure:** If the composition & performance don't work still, no camera move will save them.
5. **Frame 0 is the poster:** Most platforms pick Frame 0 as thumbnail — never open on pure black.
6. **Format-aware camera moves:** In **vertical 9:16**, **tilts, pedestals, cranes, and depth** shine; lateral trucks/pans feel cramped. In **16:9**, lateral tracking & wide scale breathe.
7. **Three clocks:** *Story time* (world duration), *Screen time* (watch duration), *Rhythm* (music beat grid: 1 beat = `60/BPM` s, 1 bar 4/4 = `240/BPM` s).
8. **Human vs Agent boundary:** *"The agent can check frames and numbers. A human checks feelings."*

### Fast Move-Selection Decision Tree (By Feeling)
- Performance speaks for itself → **Static**
- Internal change in character → **Slow Push In**
- Surroundings redefine meaning → **Slow Pull Out** (show empty space around them)
- New info is *off-frame* → **Pan / Tilt**
- New info is *already in frame* → **Rack Focus**
- Crossing space together → **Tracking / Truck**
- Need 3D shape/volume → **Orbit**
- Shock / space closing in → **Dolly Zoom** (keep corridor/door-frame depth cues)
- Relentless / no escape → **Long Take**

---

## 2. Forensic Frame-by-Frame Style Cloning Protocol (Modules A–F)

*(Extracted from Effecto Bhai's public workflow doc)*

**Numbers ONLY — never vague adjectives:**
- Bad: "fast cuts" → Good: `avg shot 42f (1.4s @ 30fps), 7 cuts/10s`
- Bad: "add zoom" → Good: `100%→112% push-in over 18f (0.6s), ease-out, on keyword`
- Bad: "nice shadow" → Good: `black 40% opacity, 90deg, 8px distance, 12px blur`
- Bad: "nice gradient" → Good: `linear 135deg, #0A1F44 (0%) → #1E6FFF (100%), static`

### The 6 Modules to Measure on Any Reference Video
1. **A — Editing Rhythm:** Total cuts, ASL (frames + sec), first 3s vs mid vs last 5s pace, A-roll/B-roll/GIF ratio, zoom frequency, exact transition frame counts (e.g., 4-frame whip, 6-frame dissolve).
2. **B — Text & Captions:** Font + free match, % frame height, safe zone, HEX, stroke/shadow, frame-by-frame pop-in/overshoot/hold/exit (`f0: 80% → f3: 108% → f5: 100%`).
3. **C — Audio Sync Offset:** SFX per 10s, **exact lead/lag in frames** vs visual cut (e.g., whoosh starts 2–3 frames *before* cut), BPM, ducking attack/release.
4. **D — Color System:** Role HEX table, scheme type, 60-30-10 split, gradients, CC slider estimates (always disclose ±5% compression shift!).
5. **E — Effects Stack:** Vignette, light sweep, drop shadow, glow, stroke, roto cutout, motion blur, grain, RGB split — **exact active frames & stacking order** (e.g., `text > stroke > drop shadow > glow > light sweep`).
6. **F — Keyframe Recipes:** Exact curve (`ease-out`, `back-out`, `overshoot 10%`), stagger delay (`2f/word`), anchor point, trigger.

### Multi-Video Clustering Rule
- **1 video** = single-source pattern (add ± tolerance).
- **2+ videos:** Separate **CORE** (within ~20% timing / ~15° hue — always do), **VARIABLE** (optional), and **OUTLIERS** (appears once — **do NOT copy**).

### Revision Memory Rule
- Use delta-timestamp fixes (`[00:12]: issue → fix`) — modify **ONLY** those frames, never re-roll untouched sections!
- Save every user correction into a persistent `editing_rules_log.md` so mistakes never repeat.

---

## 3. `JuneYaooo/rea-video` Reverse-Engineering Pipeline (21.8k ★, Apache-2.0)

Splits **any** video into layered **`VIDEO.md`** (so agents read only needed layers & save tokens!) and classifies every shot individually:
- Live footage / AI video / Avatar / 3D animation / Code-template (`Remotion`) / Screen recording / Mixed.
- Separates audio into **voice / music / SFX**, detects BPM/key, frame cadence, sensor noise, and AIGC metadata tags.
- **Key lesson:** Platform-recompressed videos wipe sensor noise, so offline tools drop from ~99% to ~88.6% — **visual agent review restores accuracy to ~99.6–100%** (checking hands, fake text, physics).

---

## 4. Additional Open-Source Agent Skills Discovered (Uninstalled)

| Skill | Repo URL | Purpose |
| :--- | :--- | :--- |
| **Grill Me** | `https://github.com/mattpocock/skills` | Interactive clarification interview before building |
| **YouTube Research** | `https://github.com/Mohcen56/ytb-research-skills` | Transcript, VPH & outlier score analysis |
| **Video Edit Kit** | `https://github.com/Mohcen56/ytb-edit-kit` | Timeline theme & sync editing toolkit |
| **OpenMotion** | `https://github.com/nexu-io/openmotion` | Open-source motion graphics toolkit |
| **MotionMaxxing** | `https://github.com/Tejashmakwana/motionmaxxing` | High-retention kinetic motion design |
| **Ponytail** | `https://github.com/dietrichgebert/ponytail` | Leaner token-saving execution |
| **Still-to-Film** | `AustinZ21/cinematic-skills` (`skills/still-to-film`) | 4x upscale + monocular depth (Depth Anything V2) + WebGL parallax camera |
| **Three.js Skills** | `CloudAI-X/threejs-skills` | 18 modular SKILL.md files (lighting, shaders, physics, postprocessing, audio, R3F) |

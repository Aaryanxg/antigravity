# Module 12 — 3D Camera Choreography & Virtual Cinematography

> **Core truth:** Virtual cameras look "cheap/CG" when they ignore physics — floating on linear curves, moving through pure black voids, or ignoring real-world meter scale. Separate **position**, **orbit**, and **aim**, ease every curve like a physical dolly, and light the air around the subject.

---

## 1. Choose the Right 3D Route (From Installed `3d-previs`)

| Route | Best For | Honest Limit |
| :--- | :--- | :--- |
| **Grey-box Previs** (`Director's Cut`) | Locking blocking, lens, 180° rule & camera move before AI video gen | Stand-in shapes only — never goes in final film |
| **Code (`Three.js` WebGL)** | Sky, sea, architecture, maps, titles, deterministic HTML scenes | Can look like a game without haze, real scale & easing |
| **Blender (`Cycles`)** | Physically real metal, glass, condensation, refraction & volumetric light | Render budget heavy; never try to model photoreal human faces in code/Blender |

**Coordinate Trap (Must Remember):** `Three.js` is **Y-up**; `Blender` is **Z-up**. Convert `(x, y, z)` → `(x, -z, y)` when sharing `camera.json` moves between them.

---

## 2. Blender Camera Rigs (Stop Keyframing Bare XYZ)

Keyframing raw location + Euler rotation causes erratic arcs and gimbal lock. Separate every axis into a **4-Empty Hierarchy Rig**:

```text
Rig_World_Root (Cube Empty)       → Moves/rotates entire rig without breaking local animation
 └── Rig_Track_Slide (Arrow)      → Pure linear dolly / truck slide (single axis)
      └── Rig_Orbit_Arm (Circle)  → Pure yaw/pitch arc around subject
           └── Camera             → Track To constraint → Rig_Aim_Target (Sphere Empty, To: -Z, Up: Y)
```

*(Built-in alternative: enable Blender's **Add Camera Rigs** extension for preset Dolly/Crane rigs.)*

### Graph Editor & Weight Rules
- Replace `Linear` with **Bézier** (`T > Bézier`) for natural inertia (ease-in / ease-out).
- Offset `Rig_Aim_Target` slightly off dead-center for intentional Rule-of-Thirds tension.
- Add a *tiny* **Noise Modifier** on rotation channels for subtle human breathing — never enough to jitter.
- **Dolly-Zoom (Vertigo Effect):** Move camera physically closer on local Z while *increasing* focal length (e.g., `50mm → 100mm`), or pull back while widening (`50mm → 24mm`). Subject scale stays locked while background perspective warps (panic, realization, or subtle luxury product isolation).

---

## 3. Three.js Camera Choreography Blueprint

- **Path:** `THREE.CatmullRomCurve3(pathPoints, false, 'centripetal', 0.5)` — smooth 3D spline through waypoints.
- **Look-at:** Separate `targetCurve` (`CatmullRomCurve3`) so gaze leads or trails naturally.
- **Easing:** Drive a proxy `{ t: 0 }` with `gsap.to(..., { ease: 'power2.inOut' })` (or custom cubic-bezier); optionally damp with `lerp` for rotational inertia.
- **HDRI Lighting Continuity:** Load an equirectangular HDRI via `RGBELoader` onto `scene.environment` so metallic/glossy surfaces stay consistently lit from every orbit angle.
- **Tone Mapping:** Use `THREE.ACESFilmicToneMapping` so highlights roll off instead of clipping harsh white.

### 4 Fixes So Three.js Looks Like Film (Not a Video Game)
1. **Real sizes in meters** + camera at **human eye height**.
2. **One dominant sun/key** (warm sun highlights + cool sky shadows — never grey/black shadows).
3. **Near, middle, far** depth layers + subtle fog/haze between them.
4. **Deterministic frame-by-frame capture** in headless browser → FFmpeg (screen recordings drop frames).

---

## 4. Blender Production Hygiene (From Installed `blender-playbook.md`)

- **Security flag always:** `blender -b --disable-autoexec --python step.py` (blocks malicious embedded scripts).
- **Cycles Glass Shadow Fix:** Mix `Glass` + `Transparent` using `Light Path > Is Shadow Ray` so objects behind glass (watch dials, screens) don't turn black.
- **Never pure black world:** Use a dark gradient backdrop, one clear key direction, and low-density volume haze (height-driven if ground mist).
- **3D Callouts & Text:** Build as real 3D geometry/curves (animate curve `bevel_factor_end` `0 → 1` to draw leader lines). Check every label stays inside `0.03–0.97` NDC at **start, middle, and end frames**.
- **Render Budget Rule:** Time **1 frame** at final settings × total frames before committing. Render **PNG image sequences** (never direct MP4), inspect first 3–4 frames early, then encode with FFmpeg (`-c:v libx264 -pix_fmt yuv420p -crf 14`).
- **Vertical 9:16:** Swap to `2160×3840` (or `1080×1920`) and **recompose** — never lazily crop a 16:9 shot.

---

## Sources Verified
- Blender 4-Empty camera rig, Add Camera Rigs, `Track To`, Bézier Graph Editor & Dolly-Zoom ([Mint.gg](https://mint.gg/), [Motionist Studio](https://motionist.studio/), [80.lv](https://80.lv/) — via live web search)
- Three.js `CatmullRomCurve3`, GSAP easing, damping & `RGBELoader` HDRI continuity ([Three.js Resources](https://threejsresources.com/), [Medium](https://medium.com/) — via live web search)
- Installed local skills: [`cinema-skill/references/blender-playbook.md`](file:///C:/Users/aditt/.gemini/config/skills/cinema-skill/references/blender-playbook.md) & [`3d-previs/SKILL.md`](file:///C:/Users/aditt/.gemini/config/skills/3d-previs/SKILL.md)

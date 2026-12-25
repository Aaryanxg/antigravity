# Module 5 — Advanced Color Science & Look Development

> Synthesized from DaVinci Resolve DWG/CST color-management best practices + `AI Film Kit/01 Skills/film-lut/SKILL.md` (`make_lut.py`).

---

## 1. Professional Node Order (Matching Mixed Cameras)
Always funnel mixed cameras (`S-Log3`, `C-Log3`, `BRAW`, `Log3G10`) into **one massive working space** — **DaVinci Wide Gamut (DWG) / DaVinci Intermediate** (or **ACEScct**):
1. **Input CST:** Camera Log → `DWG / DaVinci Intermediate`
2. **Primary Balance & Exposure:** Use **Offset wheel** (shifts RGB uniformly) + **Printer Lights** (additive lab-style Cyan/Magenta/Yellow tweaks)
3. **Shot Match:** Match skin tones (Vectorscope I-Line) + contrast across wide/medium/close-up
4. **Creative Look / Split Toning:** Subtle cool shadows + warm highlights (behaves linearly in DWG without harsh clipping!)
5. **Film Texture:** **Halation** (subtle red/orange glow on high-contrast edges) + **Film Grain** (low, organic)
6. **Output CST:** `DWG / DaVinci Intermediate` → `Rec.709 Gamma 2.4` (or `Rec.709-A`)

*(Texture goes **before** Output CST so it responds smoothly to intermediate luminance!)*

---

## 2. Reading a Reference Look (6 Exact Questions Before Touching Sliders)
1. Where do shadows sit? (crushed black vs milky lifted)
2. What tint are the shadows? (blue / green / brown)
3. What tint are the highlights? (usually opposite shadow tint)
4. Overall saturation? (period/doc = lower; modern/commercial = punchy)
5. Contrast level? (flat documentary vs hard cinematic)
6. Overall temperature? (warm vs cool)

---

## 3. `.cube` LUT Spec & Quality Rules (Spot Broken LUTs!)
- **Index order:** Red varies fastest, blue slowest (`r + N*g + N*N*b`) — inverted = swapped R/B channels.
- **Standard size:** **33** (`35,937` data lines). `17` = on-set monitoring only; `65` = log/HDR (~8 MB).
- **Line endings:** **LF** only (`\n`); CRLF breaks some readers.
- **Range:** Keep values strictly in **`0.0–1.0`** (Resolve clips out-of-range values).
- **Identity Test First:** Load an Identity LUT — if the image shifts at all, the loader is misreading it.

---

## 4. 4 Golden Look-Dev Gotchas
1. **The 70% Rule:** Almost every first grade is too strong → pull look intensity back to **~70%**.
2. **Apply one unified LUT/grade at the end** on an adjustment layer — never clip-by-clip while generating.
3. **Test on REAL skin, never color charts.**
4. **AI images are display-referred** — never apply a Log-to-Rec.709 LUT on top of them!

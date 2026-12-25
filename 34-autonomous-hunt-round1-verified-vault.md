# Autonomous Resource Hunt — Round 1 (Live API-Verified Vault)

> **Purpose:** Independently discovered, live-verified (`api.github.com`), and source-README-inspected free/open-source tools, templates, color science DCTLs, audio AI engines, and CC0 commercial-safe asset libraries — ready to plug into our workflow without paying for subscriptions or trusting random links.

---

## 1. Live-Verified GitHub Repositories (`api.github.com`, 2026-12-26)

| Repository | Stars | License | Last Push | What It Gives Us | Status |
| :--- | :---: | :---: | :---: | :--- | :---: |
| [`mifi/lossless-cut`](https://github.com/mifi/lossless-cut) | 47,578 | GPL-2.0 | 2026-12-16 | Zero-reencode FFmpeg trimmer/joiner GUI | `REF-ONLY` |
| [`Anjok07/ultimatevocalremovergui`](https://github.com/Anjok07/ultimatevocalremovergui) | 28,286 | Custom | 2026-12-18 | Desktop GUI bundling Demucs, dereverb & **Matchering 2.0** | `REF-ONLY` |
| [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | 20,933 | Apache-2.0 | 2026-12-25 | Open-source Claude Motion & CapCut alternative; **`Motion.md`** spec; imports **HyperFrames ZIPs**; lists **Antigravity** as a supported agent | `EXTRACTED` |
| [`facebookresearch/demucs`](https://github.com/facebookresearch/demucs) | 10,460 | MIT | 2024-04-24 | Hybrid Transformer stem separation (vocals/drums/bass/other) | `REF-ONLY` |
| [`WyattBlue/auto-editor`](https://github.com/WyattBlue/auto-editor) | 6,600 | Unlicense | 2026-12-25 | Automated silence/motion rough-cutting (`--export premiere`) | **`LOCAL` (31.13.0)** ✅ |
| [`Breakthrough/PySceneDetect`](https://github.com/Breakthrough/PySceneDetect) | 5,891 | BSD-3-Clause | 2026-12-23 | Shot/cut detection (`scenes.csv`) | **`LOCAL` (0.7.4)** ✅ |
| [`NatronGitHub/Natron`](https://github.com/NatronGitHub/Natron) | 5,874 | GPL-2.0 | 2026-12-25 | 32-bit float OCIO node compositor + OpenFX + headless CLI (`natron -b`) | `REF-ONLY` |
| [`Rikorose/DeepFilterNet`](https://github.com/Rikorose/DeepFilterNet) | 5,285 | Dual/Custom | 2026-11-06 | Full-48kHz deep-filtering speech noise removal | `REF-ONLY` |
| [`sergree/matchering`](https://github.com/sergree/matchering) | 2,790 | GPL-3.0 | 2026-12-25 | Reference-based audio mastering in Python (RMS/EQ/peak/width matching) | `EXTRACTED` |
| [`AcademySoftwareFoundation/OpenTimelineIO`](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | 2,186 | Apache-2.0 | 2026-12-18 | Pixar/ASWF JSON timeline interchange standard | **`LOCAL` (0.18.1)** ✅ |
| [`thatcherfreeman/utility-dctls`](https://github.com/thatcherfreeman/utility-dctls) | 462 | MIT | 2026-10-28 | Massive free Resolve DCTL & Fuse pack (Halation, Film Grain, Smooth Tetra Skin, Bleach Bypass, Subtractive Sat, Deflicker, Blanking Checker) | `EXTRACTED` |
| [`Demystify-Color/DCTLs`](https://github.com/Demystify-Color/DCTLs) | 167 | MIT | 2026-05-22 | Free Resolve DCTLs + Nico Fink coding tutorials | `REF-ONLY` |
| [`sobotka/AgX-Resolve`](https://github.com/sobotka/AgX-Resolve) | 119 | Unspecified | 2024-11-25 | Official AgX picture formation DCTL for DaVinci Resolve | `REF-ONLY` |
| [`imjszhang/awesome-code-video`](https://github.com/imjszhang/awesome-code-video) | 20 | CC0-1.0 | 2026-12-16 | Curated index of **267** inspectable, reusable video-as-code templates, recipes & styles | `EXTRACTED` |

> **Verification Catch:** Web search returned a broken/hallucinated path (`csteinmetz1/matchering` → `HTTP 404`). Live API check caught it immediately and located the real active repo: **`sergree/matchering`** (2,790★).

---

## 2. Extracted Gold From Primary READMEs (406 KB Read)

### A. `nexu-io/openmotion` — What Matters Most
- **Recreation workflow:** Paste/upload a reference video → agent breaks down shots into **`Motion.md`** → rebuilds editable HTML/CSS/JS scenes → tweak timing in Studio → render MP4.
- **HyperFrames interop:** Directly imports **HyperFrames project ZIPs** (`All projects → Import projects`), meaning templates built for HyperFrames can move cleanly into OpenMotion Studio.
- **Zero-trust note:** Cloud MCP path uses hosted endpoints + BYOK; local source mode (`Node.js` + `npm ci`) keeps control local. Don't run installers without checking first.

### B. `imjszhang/awesome-code-video` — Reusable Templates Worth Bookmarking
| Template / Pack | Engine | Use Case | License / Caveat |
| :--- | :--- | :--- | :--- |
| **`Ink Press`** (`Vincentwei1021/video-shotcraft`) | Remotion (36.2s, 10 shots) | Warm paper + ink + amber SaaS / research product launch | Replace screenshots/copy/SFX |
| **`Paper-Cut Five-Layer Motion`** (`HeiGeAi/Paper-Cut`) | HyperFrames / GSAP (20s) | Editorial torn-paper collage parallax for history/people explainers | Re-align extraction masks for new art |
| **`SwiftClip` Scenes** (`zz41354899/SwiftClip`) | Remotion (13 modular scenes) | `ProductLaunch`, `CodeReveal`, `DataViz`, `BrandReveal`, `MetricDashboard`, `CountdownTimer`, `Timeline`, `LowerThird` | MIT scene code (Remotion license separate) |
| **`Podcast Audiogram` & `Word-Highlighted Captions`** | Remotion official | Waveform podcast clips & TikTok/Reels word-highlight captions | Check Remotion org license for teams |
| **`explainroo`** (`vincentsch/explainroo`) | `script.md + scenes.js + video.json` | Clean explainer & product-demo agent pattern | MIT repo (site MP4s not redistributable) |
| **`Motion Canvas` official examples** | Motion Canvas (MIT) | `Smooth Parallax`, `Deferred Lights`, `Could This Asset Be Code` | Great procedural learning references |

### C. `thatcherfreeman/utility-dctls` — Standout Free Resolve Tools (MIT)
- **Film look & skin protection:** `Halation DCTL`, `Film Grain DCTL`, `Bleach Bypass DCTL`, `Subtractive Saturation DCTL`, `Smooth Tetra Skin DCTL`, `Smooth Tetra Contrast Skin DCTL`, `Dye Simulator DCTL`.
- **Utility & QC Fuses/DCTLs:** `Deflicker Timelapse Fuse`, `LUT Smoother Fuse`, `Blanking Checker DCTL`, `ACES Exposure DCTL`, `Arri LogC3 EI Conversion DCTL`, `Gamut Compression DCTL`, `Banding Suppression DCTL`, `LGGO Temperature Tint DCTL`.

### D. `sergree/matchering` — Zero-Subscription Audio Mastering
- **Two-file workflow:** `TARGET` (your mix) + `REFERENCE` (a clean pro track you love) → matches **RMS loudness, frequency response, peak amplitude, and stereo width** automatically using its open-source **Hyrax brickwall limiter**.
- Supports **multiple weighted references** (`reference_weights_levels` vs `reference_weights_frequencies` separately!).
- Available as Python library (`pip install matchering`), Docker image, ComfyUI node, or built straight into **UVR5 Desktop**.

---

## 3. Verified Commercial-Safe / CC0 Asset Vault

| Asset Type | Platform | License | Attribution? | Watch-Out |
| :--- | :--- | :--- | :---: | :--- |
| **HDRIs (up to 16k), PBR Textures, 3D Models** | **Poly Haven** | CC0 (Public Domain) | No | Gold standard for Blender/Three.js |
| **PBR Textures & Architectural HDRIs** | **ambientCG** | CC0 (Public Domain) | No | Huge surface variety |
| **4K Stock Video, Motion BG, Music & SFX** | **Pixabay** | Pixabay Content License | No | Avoid defamatory use of identifiable people |
| **Cinematic B-Roll & Photos** | **Pexels** | Pexels License | No | Free for commercial edits |
| **Raw Foley, Room Tone & Ambience** | **Freesound** | Mixed (`CC0` / `CC-BY` / `NC`) | Depends | **ALWAYS filter by `Creative Commons 0`** |
| **Fonts (incl. Variable Fonts)** | **Google Fonts** | SIL OFL / Apache | No | Safe for commercial titles & embedding |

---

## Sources & Verification
- All 14 active GitHub repos live-checked via `api.github.com` on 2026-12-26 (stars, SPDX license, `pushed_at`, description).
- 4 primary READMEs downloaded to scratch & inspected (`openmotion` 64 KB, `utility-dctls` 176 KB, `matchering` 9 KB, `awesome-code-video` 155 KB).
- Asset platforms cross-checked via live web search (`Poly Haven`, `ambientCG`, `Pixabay`, `Pexels`, `Freesound`, `Google Fonts`).

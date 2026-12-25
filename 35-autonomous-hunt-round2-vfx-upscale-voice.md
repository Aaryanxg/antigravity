# Autonomous Resource Hunt — Round 2 (VFX, Upscaling, Motion & Local Voice)

> **Hardware context:** Local laptop has **NVIDIA RTX 5070 Laptop (8 GB VRAM)**, `336 GB` free disk, and `torch 2.16.0+cpu` currently installed. All 14 repos below were **live-verified via `api.github.com` on 2026-12-26** — none were auto-installed.

---

## 1. AI Rotoscoping, Background Removal & Alpha Matting

| Repository | Stars | License | Last Push | Best Role | Practical Note (8 GB VRAM) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| [`PeterL1n/RobustVideoMatting`](https://github.com/PeterL1n/RobustVideoMatting) | 9,745 | GPL-3.0 | 2024-04-02 | Lightweight real-time streaming human matting (PyTorch/ONNX) | Very light; great for clean talking-head cutouts |
| [`ZhengPeng7/BiRefNet`](https://github.com/ZhengPeng7/BiRefNet) | 4,564 | MIT | 2026-12-23 | High-res hair/fur/object cutout (still frames & ComfyUI nodes) | Ideal for thumbnails, product cutouts & hero frames |
| [`pq-yang/MatAnyone`](https://github.com/pq-yang/MatAnyone) | 1,657 | Custom | 2026-03-04 | CVPR 2025 click-once target-assigned video matting | Check license before commercial use |
| [`pq-yang/MatAnyone2`](https://github.com/pq-yang/MatAnyone2) | 986 | Custom | 2026-07-28 | CVPR 2026 Highlight — Matting Quality Evaluator for tough real-world edges | Check license; stronger temporal stability on hair |

**Pro stack:** Target/track subject (`MatAnyone 2` / `SAM`) → refine fine edges/hair (`BiRefNet`) → composite in **Resolve / Natron / FFmpeg** with matching grain + light-wrap (see [10-humanized-editing-indian-creators-vfx-motion.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/10-humanized-editing-indian-creators-vfx-motion.md)).

---

## 2. Video Upscaling, Restoration & Frame Interpolation (Topaz Alternatives)

| Repository | Stars | License | Last Push | Best Role |
| :--- | :---: | :---: | :---: | :--- |
| [`upscayl/upscayl`](https://github.com/upscayl/upscayl) | 54,899 | AGPL-3.0 | 2026-12-25 | Point-and-click Vulkan/Real-ESRGAN **image** upscaler (thumbnails, stills, archival photos) |
| [`k4yt3x/video2x`](https://github.com/k4yt3x/video2x) | 23,279 | AGPL-3.0 | 2026-03-07 | Classic automated **video** upscale + RIFE interpolation wrapper |
| [`chaiNNer-org/chaiNNer`](https://github.com/chaiNNer-org/chaiNNer) | 6,259 | GPL-3.0 | 2026-11-13 | Visual node-graph pipeline builder (PyTorch/ONNX/NCNN/TensorRT) for custom restore chains |
| [`TNTwise/REAL-Video-Enhancer`](https://github.com/TNTwise/REAL-Video-Enhancer) | 2,534 | AGPL-3.0 | 2026-11-17 | All-in-one GUI combining **RIFE** interpolation + upscale + denoise + decompress + scene detection |

*Restraint rule:* Only upscale/interpolate low-res or slow-mo shots that truly need it — over-sharpened AI faces look waxy and fake.

---

## 3. Programmatic Motion, Math Explainers & Web Timelines

| Repository | Stars | License | Last Push | Best Role |
| :--- | :---: | :---: | :---: | :--- |
| [`ManimCommunity/manim`](https://github.com/ManimCommunity/manim) | 44,896 | MIT | 2026-12-25 | 3Blue1Brown-style math, physics, algorithm & chart explainers in Python |
| [`theatre-js/theatre`](https://github.com/theatre-js/theatre) | 13,440 | Apache-2.0 | 2024-08-14 | Visual timeline editor for **Three.js** / HTML / SVG motion choreography |

---

## 4. Zero-Subscription Local Voiceover, Cloning & Fast STT

| Repository | Stars | License | Last Push | Best Role | Practical Note |
| :--- | :---: | :---: | :---: | :--- | :--- |
| [`ggml-org/whisper.cpp`](https://github.com/ggml-org/whisper.cpp) | 56,450 | MIT | 2026-12-11 | Ultra-fast pure C/C++ offline STT → `.srt`/`.json` | Zero Python dependency bloat |
| [`SWivid/F5-TTS`](https://github.com/SWivid/F5-TTS) | 15,817 | MIT | 2026-12-24 | Zero-shot flow-matching voice cloning from short ref clip | Great for expressive narration (use ethically with consent!) |
| [`hexgrad/kokoro`](https://github.com/hexgrad/kokoro) | 11,029 | Apache-2.0 | 2025-08-06 | Tiny **82M-param** open-weight TTS trained on public-domain audio | Blazing fast even on CPU; crisp preset narrators |
| [`0xShug0/audio.cpp`](https://github.com/0xShug0/audio.cpp) | 5,146 | Custom | 2026-12-25 | Unified pure-C++ `ggml` inference engine for audio models (F5-TTS, Kokoro, STT/VAD) | Best way to avoid Python/PyTorch dependency clashes on Windows |

> **Honest Local Recommendation:** Since our machine currently has `torch 2.16.0+cpu` (no CUDA torch yet), **`ggml`-based C++ tools (`whisper.cpp` / `audio.cpp`)** or **tiny CPU-friendly `Kokoro-82M`** avoid breaking your Python environment until you intentionally upgrade to CUDA PyTorch for the RTX 5070.

---

## Sources & Verification
- All 14 GitHub repositories verified live via `api.github.com` on 2026-12-26 (stars, SPDX license, `pushed_at`, description).

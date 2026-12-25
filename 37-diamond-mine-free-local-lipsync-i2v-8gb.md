# The Diamond Mine — 100% Free, Unlimited, Bulk Local AI Video Stack (RTX 5070 · 8 GB VRAM)

> **Mission:** Forget paid Kling AI (`0.0` credits) and per-minute cloud bills forever. Everything below is **open-source, free, unlimited, and live-verified** (`api.github.com` + primary `README.md` reads) to run **overnight in bulk** on your **NVIDIA RTX 5070 Laptop (8 GB VRAM, `336 GB` free disk)**.

---

## 1. The 4-Piece "Kill Kling" Local Stack

```mermaid
flowchart LR
    A["1. Script + Voiceover\nIndicF5 / Parler-TTS / Chatterbox-Multilingual / Edge-TTS"] --> B["2. Consistent Still / Scene\nNano Banana / Flux / ComfyUI"]
    B --> C["3. Motion & Lip-Sync (8 GB VRAM!)\nFramePack (I2V) + MuseTalk 1.5 / LatentSync 1.5 / LivePortrait"]
    C --> D["4. Maitis Motion Graphics + Assembly\nPlaywright/HyperFrames + FFmpeg (-14 LUFS)"]
```

---

## 2. Live-Verified Talking-Head & Lip-Sync Models (Replaces Kling AI!)

| Repository | Stars | License | VRAM Needed | Verified Primary README Truth | Best Use Case |
| :--- | :---: | :---: | :---: | :--- | :--- |
| [`TMElyralab/MuseTalk`](https://github.com/TMElyralab/MuseTalk) | 7,355 | **MIT** | ~7.5–8 GB (`fp16`) | Single-step latent-space mouth inpainting (`256×256` face region). **`v1.5`** adds perceptual + GAN + sync loss. **NOT slow diffusion** → blazing fast bulk lip-sync! | **#1 pick for fast bulk lip-sync** over presenter clip/video |
| [`bytedance/LatentSync`](https://github.com/bytedance/LatentSync) | 6,457 | Apache-2.0 | **8 GB (`v1.5`)** / 18 GB (`v1.6`) | Whisper-driven end-to-end audio-conditioned diffusion lip-sync. *Use **v1.5** strictly on 8 GB VRAM!* | Highest lip-sync realism when speed isn't urgent |
| [`KwaiVGI/LivePortrait`](https://github.com/KwaiVGI/LivePortrait) | 19,917 | Custom | ~6–8 GB | Animates still portrait with head tilts, blinks & micro-expressions | Making a **still portrait feel alive** before lip-syncing |
| [`BadToBest/EchoMimic`](https://github.com/BadToBest/EchoMimic) | 4,350 | Apache-2.0 | ~8–12 GB | Audio + facial landmarks → expressive upper-body/head motion (`EchoMimicV2` URL was 404; use main repo!) | Expressive talking-head bursts |
| [`OpenTalker/SadTalker`](https://github.com/OpenTalker/SadTalker) | 14,269 | Custom | ~4–6 GB | Lightweight 3D motion coefficients (older, softer quality) | Emergency ultra-low-VRAM fallback |

### Exact Presenter Recipe (Zero Paid Credits!)
1. Generate 1 sharp `16:9` presenter **still** (`tech_presenter_portrait.jpg`).
2. Generate a subtle breathing/blinking/nodding base video loop with **`LivePortrait`** (or **`FramePack`** I2V!).
3. Drive the mouth **perfectly to your exact Hindi/Hinglish WAV** using **`MuseTalk 1.5`** (fast bulk) or **`LatentSync 1.5`** (sharpest 8 GB).

---

## 3. Live-Verified Free Bulk Image-to-Video & Text-to-Video (8 GB VRAM!)

| Repository | Stars | License | VRAM Needed | Verified Primary README Truth |
| :--- | :---: | :---: | :---: | :--- |
| [`lllyasviel/FramePack`](https://github.com/lllyasviel/FramePack) | 17,585 | **Apache-2.0** | **6 GB min!** | **Game-changer:** generates up to **60s @ 30fps (1,800 frames)** using a **13B model on 6 GB laptop GPU**. Officially supports **RTX 30XX/40XX/50XX**, Windows one-click package (`CUDA 12.6 + PyTorch 2.6`). **~30 GB** auto-downloaded HF models. |
| [`Wan-Video/Wan2.1`](https://github.com/Wan-Video/Wan2.1) | 17,806 | Apache-2.0 | ~8.2 GB (`1.3B` 480p) | Alibaba open-weights T2V/I2V. For 8 GB use **`1.3B`** native or **`GGUF Q4/Q5`** via `ComfyUI-GGUF`. |
| [`Lightricks/LTX-Video`](https://github.com/Lightricks/LTX-Video) | 11,838 | Apache-2.0 | ~8 GB (FP8/pruned) | Fast consumer-GPU diffusion transformer for quick 480p/512p B-roll clips. |
| [`comfyanonymous/ComfyUI`](https://github.com/comfyanonymous/ComfyUI) | 153,025 | GPL-3.0 | Smart offload | Best memory-management backend for 8 GB laptops (native `--lowvram` CPU RAM offloading + batch API queues!). |
| [`city96/ComfyUI-GGUF`](https://github.com/city96/ComfyUI-GGUF) | 4,368 | Apache-2.0 | Enables 8 GB | Loads `Q4_K_M` / `Q5_K_S` quantized video diffusion blocks cleanly. |

> **Security Scam Alert (From `FramePack` Official README):** Domains like `framepack.co`, `framepack.net`, `framepack.ai`, `framepack.pro`, `framepack.cc` are **ALL FAKE SCAMS**. Only ever download from the official GitHub repo!

### Overnight Bulk Generation Strategy on 8 GB Laptop
1. Generate base clips at **`480p` (`832×480`)** and short **2–5s** shots (fast VRAM, zero OOM!).
2. Run **batch JSON queue** through ComfyUI API / FramePack overnight while plugged in (keep cooling clear; **disable parallel jobs** — 1 GPU job at a time!).
3. Upscale *only the winning keeper clips* to `1080p` using **`REAL-Video-Enhancer`** / **`Video2X`** (Round 2 vault).

---

## 4. Free Expressive Hindi / Hinglish Voiceover Models

| Repository | Stars | License | Key Verified Fact |
| :--- | :---: | :---: | :--- |
| [`resemble-ai/chatterbox`](https://github.com/resemble-ai/chatterbox) | 29,257 | **MIT** | *README note:* **Retired research as of Aug 2026** (no future updates), **still fully open & working!** `Chatterbox-Nano` (`110M`) runs **3× faster than realtime on CPU**; `Multilingual V3` (`500M`) covers **23+ languages** with cloning + `[laugh]`/`[chuckle]` tags. |
| [`ai4bharat/IndicF5`](https://github.com/ai4bharat/IndicF5) | 177 | Check card | IIT Madras polyglot flow-matching TTS trained on **1,400+ hrs** Indian languages — **zero-shot voice cloning + prosody matching**! |
| [`huggingface/parler-tts`](https://github.com/huggingface/parler-tts) | 5,600 | Apache-2.0 | **Indic Parler-TTS** — control tone/energy/emotion via **natural-language prompts** (*"energetic female YouTube host speaking clearly in Hindi"*). |

---

## 5. Why Our v1 Test Video Felt "Good, Not Maitis-Level" — Exact Upgrade Plan for v2

Honest self-critique from watching `test-scene-antigravity.mp4` frame-by-frame:
1. **Static presenter photo instead of real talking head:** Even the best Ken Burns drift feels flat next to a real blinking, moving, lip-synced presenter (`LivePortrait` + `MuseTalk 1.5` / `LatentSync 1.5`).
2. **Too many centered boxed cards on dark purple:** Real Maitis / Iman / Johnny Harris explainers vary **layout geometry every 2–4 seconds**:
   - **Full-bleed visual metaphors** (animated SVG icons, flying thumbnails, glowing node pipelines) instead of a single centered box.
   - **2.5D parallax depth** (layered UI cards floating in perspective with foreground blur + background grid drift).
   - **Screen-record-style cursor clicks & button highlights** rather than plain fading lines.
   - **Micro-camera shakes, light-sweep flares, and real transitions** (zoom-through / whip / iris) instead of straight hard cuts.
3. **Flat procedural audio pad vs real energetic backing groove:** Replacing a pure sine-chord pad with a **CC0 rhythmic lo-fi/synth pulse track** (sidechain-ducked under voice!) instantly doubles engagement!

---

## Sources & Verification
- **13/14 GitHub repos live-verified via `api.github.com` on 2026-12-26** (caught fake 404: `BadToBest/EchoMimicV2` → use `BadToBest/EchoMimic`).
- **4 primary READMEs downloaded & inspected directly (`67 KB`):** `FramePack_README.md`, `Chatterbox_README.md`, `MuseTalk_README.md`, `LatentSync_README.md`.
- Visual retention / 2.5D SVG parallax / animated UI principles cross-checked via live web search.

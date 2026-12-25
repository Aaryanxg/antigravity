# Zero-Laptop-Load Cloud Stack — Free Kaggle 2× T4 (32 GB VRAM) Playbook

> **Source video analyzed end-to-end:** `Get a FREE VPS with 32GB T4 GPU (No Credit Card!)` — *Tech with Kumaresan* (`https://youtu.be/QYYeU9UAAn0`, `10m 58s`, full transcript read).
> **Companion repo:** `https://github.com/kumaresankp/kaggle_32gpu_free`
> **Why this matters for you:** Your laptop (`RTX 5070 8 GB`) stays **cool, quiet, and 100% free** for your other work while **Kaggle's free cloud GPUs** crunch all heavy AI video/lip-sync/LLM workloads!

---

## 1. Exact Free Kaggle Hardware & Limits
- **GPUs:** **2× NVIDIA T4 (16 GB VRAM each = 32 GB total VRAM)**
- **Cost:** **₹0** — **No credit card / debit card required**
- **Unlock requirement:** Account + **mobile number verification** (enables Accelerator → `GPU T4 x2`)
- **Quota:** **~30 hours/week** (resets weekly; **always STOP the session** when done!)

---

## 2. Smart Workload Split (Zero Load on Your Laptop!)

| Heavy Task → Run on **FREE Kaggle (2× T4, 32 GB)** | Light Task → Run on **Your Laptop (Fast & Cool)** |
| :--- | :--- |
| **`LatentSync 1.6` (18 GB VRAM!)** — sharp `512×512` lip-sync | `edge-tts` / `Indic` voiceover prep |
| **`MuseTalk 1.5`** — bulk fast talking-head lip-sync | `Playwright` + HTML5 Maitis motion graphics |
| **`FramePack` / `Wan 2.1` / `LTX-Video`** — overnight I2V batches | `PySceneDetect` + `auto-editor` + `OTIO` rough cuts |
| **`LivePortrait`** — portrait blink/head motion | `FFmpeg` final assembly, captions & `-14 LUFS` master |
| **`Ollama` / Open LLMs** (e.g. Qwen 8B+) + Cloudflare Tunnel | Read-only QC (`video_qc_inspector.py`) |

---

## 3. Exact Setup Flow (From `QYYeU9UAAn0`)

1. Sign in to **Kaggle** → verify **phone number** in profile settings.
2. Create **New Notebook** → Settings → **Accelerator: `GPU T4 x2`** → turn **Internet: ON**.
3. **For LLMs (Ollama route shown in video):**
   - Install `zstd` (needed for archive extraction) + install **Ollama** Linux binary inside the notebook (prefix shell commands with `!`).
   - Start `ollama serve` in background, pull your model (e.g., `ollama pull ...`), verify `/api/tags` / `/v1/models`.
4. **Expose via Cloudflare Tunnel (`cloudflared`):**
   - Install `cloudflared` → run tunnel pointing to the local port (e.g., `http://localhost:11434` for Ollama or `7860` for Gradio / `8188` for ComfyUI).
   - Gives you a temporary `https://...trycloudflare.com` URL — plug `<URL>/v1` into VS Code / Cline / coding agent as an OpenAI-compatible endpoint (API key placeholder: `ollama`).
5. **Cleanup (Critical Quota Hygiene!):**
   - Download outputs (`.mp4` / notebook) → **STOP the GPU session immediately** (or close/delete temp notebook) so you don't accidentally burn all 30 weekly hours!

---

## 4. Honest Security & ToS Checklist
- ✅ **100% legitimate & ToS-safe** (unlike sketchy GitHub Actions RDP tricks from `Hamza Editz`!).
- ⚠️ **Quick-tunnel URLs are public** to anyone who guesses/has the link — **never** expose personal files, API keys, or persistent auth on a `trycloudflare.com` tunnel.
- ⚠️ **Always stop your Kaggle session** right after downloading your rendered `.mp4` clips.
- ⚠️ **Don't expect "always-on 24/7 VPS"**: Kaggle sessions time out when idle/maxed — treat it as a **free burst GPU render farm** (generate 20–50 clips → download → stop session!).

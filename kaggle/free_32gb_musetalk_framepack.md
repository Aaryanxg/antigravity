# Free Kaggle `2× T4 (32 GB VRAM)` — Zero-Laptop-Load Notebook Guide

> **Use this whenever you need REAL lip-sync or AI video clips without heating up your laptop.**
> - Cost: **₹0** (no credit card — just mobile number verification on Kaggle)
> - Quota: **~30 hours/week** (`Accelerator: GPU T4 x2`, `Internet: ON`)
> - **Always click `Stop Session`** right after downloading your output `.mp4`!

---

## Cell 1 — Verify GPU & Free Disk
```python
!nvidia-smi --query-gpu=name,memory.total --format=csv
!df -h /kaggle/working
```
*Expect two `Tesla T4, 15360 MiB` lines (32 GB total VRAM).*

---

## Cell 2A — Fast Bulk Lip-Sync (`MuseTalk 1.5`, MIT)
Use when you have a presenter image/video (`presenter.mp4` or `presenter.jpg`) + your Hindi/Hinglish WAV (`voice.wav`) uploaded as a Kaggle Dataset:
```bash
!git clone --depth 1 https://github.com/TMElyralab/MuseTalk.git /kaggle/working/MuseTalk
%cd /kaggle/working/MuseTalk
!pip install -q -r requirements.txt
!pip install -q --no-cache-dir openmim && !mim install mmengine "mmcv>=2.0.1" "mmdet>=3.1.0" "mmpose>=1.1.0"
# Follow repo's official download_weights.sh to pull v1.5 weights
!bash download_weights.sh
```
*Run inference from the repo's `scripts/inference.py` pointing `--inference_config` to your uploaded video + `voice.wav`, then download the finished `.mp4` from Kaggle's Output pane!*

---

## Cell 2B — Sharp `512×512` Lip-Sync (`LatentSync 1.5` = 8 GB / `1.6` = 18 GB)
*Fits effortlessly on Kaggle's free T4!*
```bash
!git clone --depth 1 https://github.com/bytedance/LatentSync.git /kaggle/working/LatentSync
%cd /kaggle/working/LatentSync
!bash setup_env.sh
# Launch Gradio demo or CLI inference.sh with your presenter video + Hindi WAV
```

---

## Cell 2C — Overnight Bulk Image-to-Video (`FramePack`, Apache-2.0)
*Official GitHub ONLY — never download from fake `.co`/`.ai`/`.pro` domains!*
```bash
!git clone --depth 1 https://github.com/lllyasviel/FramePack.git /kaggle/working/FramePack
%cd /kaggle/working/FramePack
!pip install -q -r requirements.txt
!python demo_gradio.py --share
```
*Upload your hero still (`presenter.jpg` / scene frame), generate 2–5s clips at `480p`, download the `.mp4` keepers, then upscale winners locally only when needed.*

---

## Cell 3 — Optional: Free Zero-Shot 43-Lang Voice Cloning (`ZONOS3-Mini`, MIT)
```bash
!git clone --depth 1 https://github.com/Zyphra/ZONOS3-Mini.git /kaggle/working/ZONOS3-Mini
# Only 2.4 GB VRAM (even runs faster than realtime on CPU!) — commercial use allowed.
```

---

## Security & Quota Hygiene Checklist
- [ ] **Never** paste API keys, Hugging Face write tokens, or passwords into a public Kaggle notebook or `trycloudflare.com` tunnel.
- [ ] Keep Kaggle notebook visibility set to **Private**.
- [ ] Download your finished `.mp4` clips → **click `Stop Session` immediately** so you save your 30 weekly GPU hours.

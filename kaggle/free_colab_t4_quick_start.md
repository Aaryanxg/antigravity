# Google Colab Free `T4 (15 GB VRAM)` — Instant Start (While Kaggle Cooldown Ends)

> **Why use this today:** Brand-new Kaggle accounts show *"Your account is too new to use accelerators"* for ~24–72 hours. **Google Colab Free `T4 (15 GB VRAM)`** works **immediately today** (`~2–4 hrs/day` dynamic free quota, `~12.7 GB` system RAM, `~300–500 MB` laptop RAM).

---

## 3-Click Setup
1. Open **`https://colab.research.google.com`** → sign in with Google → **`New Notebook`**.
2. Top menu: **`Runtime → Change runtime type → T4 GPU → Save`**.
3. Paste **Cell 1**, then **Option A (`FramePack`)** OR **Option B (`MuseTalk 1.5`)** — run one at a time!

---

## Cell 1 — Verify `T4 (15 GB VRAM)` & Disk
```python
!nvidia-smi --query-gpu=name,memory.total --format=csv
!df -h /content
```
*Expect: `Tesla T4, 15360 MiB`.*

---

## Cell 2A — `FramePack` (Best Free Image-to-Video, `6 GB` Min VRAM!)
*Official GitHub ONLY — never use unofficial `.co`/`.ai`/`.pro` clones!*
```bash
!git clone --depth 1 https://github.com/lllyasviel/FramePack.git /content/FramePack
%cd /content/FramePack
!pip install -q -r requirements.txt
!python demo_gradio.py --share
```
- Click the **`https://xxxxx.gradio.live`** link printed below → upload your hero image → generate `2–5s` clips at `480p` → **download immediately** before closing tab!

---

## Cell 2B — `MuseTalk 1.5` (Fast Real Talking Lip-Sync, MIT)
```bash
!git clone --depth 1 https://github.com/TMElyralab/MuseTalk.git /content/MuseTalk
%cd /content/MuseTalk
!pip install -q -r requirements.txt
!pip install -q --no-cache-dir openmim
!mim install mmengine "mmcv>=2.0.1" "mmdet>=3.1.0" "mmpose>=1.1.0"
!bash download_weights.sh
```
- Upload `presenter.jpg` (or short `.mp4`) + your Hindi `.wav` via the **Files (folder icon)** on the left sidebar, run `scripts/inference.py`, and download the output `.mp4` right away!

---

## Quota & Safety Rules
- [ ] **Download outputs immediately** — Colab wipes `/content` on disconnect (`~90 min` idle timeout).
- [ ] When done: **`Runtime → Disconnect and delete runtime`** to preserve daily free GPU allowance.
- [ ] Never paste API keys/passwords into a public notebook.
- [ ] After `2–3 days`, switch heavy bulk batches back to **Kaggle `GPU T4 x2 (32 GB VRAM, ~30 hrs/wk)`**: [free_32gb_musetalk_framepack.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/kaggle/free_32gb_musetalk_framepack.md).

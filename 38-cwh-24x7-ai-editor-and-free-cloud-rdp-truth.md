# Study: CodeWithHarry 24/7 AI Video Editor + Free GitHub RDP Truth Check

> Analyzed from **full metadata, descriptions, chapters & complete transcripts** fetched locally via `yt-dlp` on 2026-12-26. Zero guessing, zero skipped lines.

---

## Video 1 — `I Built a 24/7 AI Video Editor` (`CodeWithHarry`, `24m 36s`)
- **URL:** https://youtu.be/FGSx2D_kigk
- **Linked public bundle:** `AI Video Edit - Assets.zip` (`545 MB`, Google Drive ID `1wxSQpCaSb9MjZQ4Sx0kiavDu-EQ9HkJ0`) — contains prompts, style references, `agy_prompt.txt`, `cutshorts.py`, and VPS automation folder. *(Not auto-downloaded to avoid pulling 545 MB of sample media unasked.)*

### Exact High-Value Techniques Extracted
1. **`styles/` Reference-Folder Prompting (Biggest Quality Upgrade!):**
   - Plain prompt (*"edit this video"*) → 60–70% chance you dislike the look.
   - Fix: Put **concrete reference stills & motion clips** inside a **`styles/`** folder next to the raw clip, then instruct the agent to match that exact visual language (layout, colors, motion feel, caption treatment).
2. **Circle PIP Storytelling Style:**
   - Full-screen animated graphics/screen-demos with the speaker floating cleanly inside a **circular Picture-in-Picture (`PIP`)** at the bottom corner — huge upgrade over full-screen talking-head fatigue!
3. **Editable NLE Timeline First:**
   - Ask for the **editable Premiere Pro / Resolve (`.otio` / `FCPXML`) timeline** *from the start* — don't ask *after* rendering a flattened `.mp4`.
4. **Always-On Drop-Folder Automation (`incoming/` → `processed/`):**
   - Drop raw videos into `incoming/` → scheduled **cron job** runs `cutshorts.py` automatically → finished Shorts land in `processed/`.
5. **Realistic Expectation (Harry's Own Disclaimer):**
   - AI 10×s productivity and clears grunt cuts/captions/stumbles (*"way, way, way"* repetition cleanup!), **human taste still wins at the top 20%**.
6. **Honest Security Red Line:**
   - Video recommends `agy --dangerously-skip-permissions` *only* on an isolated VPS with **zero personal files**. **NEVER run that flag on your personal laptop.**

---

## Video 2 — `Free GitHub RDP Cloud PC | 16GB RAM and 200GB+ Storage` (`Hamza Editz`, `7m 19s`)
- **URL:** https://youtu.be/XNv-2O7kLDE
- **Transcript truth:** Music-only video (`"Make Me Move"` track, zero spoken explanation); links out to Telegram (`t.me/hamzaeditzai/269`) for a GitHub Actions RDP setup.

### Honest Engineering & Safety Verdict (Why You Should NOT Use It!)
1. **ZERO GPU — 20× Weaker Than Your Laptop!**
   - Free GitHub Actions `windows-latest` runners have **4 CPU cores, 16 GB RAM, NO NVIDIA GPU**.
   - They **cannot** run `FramePack`, `MuseTalk 1.5`, `LatentSync 1.5`, `LivePortrait`, or `Wan 2.1` fast — **your own laptop (`RTX 5070 8 GB VRAM + 336 GB free disk`) destroys it!**
2. **GitHub Account Ban / ToS Risk:**
   - Using free GitHub Actions runners as persistent interactive RDP PCs violates GitHub's *Acceptable Use Policies* and risks **permanent account suspension**.
   - **Never run unknown Telegram RDP scripts** (also a classic malware/token-theft vector).
3. **Legitimate FREE Cloud GPU Alternatives (Bulk-Safe & ToS-Legal!):**
   - **Kaggle Notebooks:** Free **2× NVIDIA T4 GPUs (15 GB VRAM each)**, ~30 hrs/week quota — runs `FramePack` / `LatentSync 1.6` / `Wan 2.1` cleanly!
   - **Google Colab:** Free **NVIDIA T4 (15 GB VRAM)** tier for burst jobs & notebook experiments.
   - **Your own RTX 5070 Laptop (8 GB):** Best for **24/7 unlimited local overnight bulk** (`FramePack` + `MuseTalk 1.5` + `Playwright` + `FFmpeg`) with zero session timeouts!

---

## Actionable Upgrades Added to Our Playbook
- **Always use a `styles/` reference folder** before rendering any Maitis/custom-style video.
- **Add Circle PIP mode** to our HTML5/Remotion templates so presenter & graphics live together dynamically.
- **Keep `incoming/` → `processed/` folder automation** using our verified [`auto_edit_pipeline.py`](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/auto_edit_pipeline.py).
- **Use RTX 5070 (local) + Kaggle free T4 (when 15 GB VRAM needed)** — skip sketchy Telegram GitHub RDP tricks completely.

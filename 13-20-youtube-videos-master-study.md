# Master Study — 20 User-Provided YouTube Videos

> **Honest Scope:** All 20 videos' metadata, descriptions, chapters, and links were fetched via `yt-dlp`. Full spoken transcripts were captured and analyzed for **10 videos** (`#02, #03, #04, #08, #09, #10, #16, #17, #18, #20`; 156 KB total). The remaining **10 videos** returned YouTube `HTTP 429` on captions during batch fetch, so their analysis comes from verified **descriptions, chapters, and linked resources** (`#19` Tech Shutter includes all 7 prompts word-for-word in its description!).

---

## 1. Verified GitHub Repos Extracted & Checked Live (`api.github.com`)

| Repo | Stars | License | Purpose |
| :--- | ---: | :--- | :--- |
| `heygen-com/hyperframes` | 113,736 | Apache-2.0 | Open-source AI video editor / frame-by-frame code-to-MP4 |
| `remotion-dev/remotion` | 81,481 | Source-available | Programmatic React/TS video & kinetic motion graphics |
| `SYSTRAN/faster-whisper` | 27,800 | MIT | Fast CTranslate2 speech-to-text & caption timestamps |
| `bradautomates/claude-video` | 24,369 | MIT | `/watch` — downloads, extracts frames & transcribes video for agents |
| `JuneYaooo/rea-video` | 21,815 | Apache-2.0 | Reverse-engineer ANY video shot-by-shot (camera, lighting, pacing) |
| `CloudAI-X/threejs-skills` | 5,670 | MIT | Modern Three.js 3D scenes, lighting, camera & surfaces |
| `AustinZ21/cinematic-skills` | 463 | MIT | Agent skills for camera language, shot planning, still-to-film |
| `workwithluvsankhla-commits/directors-cut-3d` | 5 | MIT | Free open-source 3D camera blocking & reference export |

> **Other notable free links found (NOT auto-downloaded/installed):**
> - Vaibhav Sisinty's 41-page playbook: `https://stayingahead.com/antigravity-editing-playbook`
> - Goretska AI's Reverse Engineer Any Style (REAS) Doc: `https://docs.google.com/document/d/13YaxCN6T0HR3kakTQs7rWVeH0UqGOGE3G8th3QZL09k/edit`
> - Effecto Bhai's Workflow Doc (Grill Me / HyperFrames / Ponytail): `https://docs.google.com/document/d/1uHSpE_erk01GY5zLhkuTsrmx_jCZmXzPm4OIEwVWdOg/edit`
> - Luv Sankhla's ISRO project Drive folder: `https://drive.google.com/drive/folders/1FDrAaoc-TlmABMwrNyh9-uAcBQv_M8mB`
> - The AI Learning 7-Skill Kit: `https://drive.google.com/file/d/1Bl8gq5lMWIgZ7u31jA3azJKofCuePfr5/view`
> - Ajay K Meena Master Prompt Folder: `https://drive.google.com/drive/folders/1pz03_89x4KUvij3MW65_Qu8n_8RLeCe6`

---

## 2. Core Production Workflows Learned (Synthesized Across All 20 Videos)

### A. The Universal 7-Step AI Video Editing Loop
*(Consistent across Vaibhav Sisinty #16, Goretska AI #18, Tech Shutter #19, TECH GPT #09, Santhosh Kumar #20, AI Biceps #15)*
1. **Clean project folders:** `references/`, `assets/`, `notes/`, `output/` + `README.md`.
2. **Analyze 2–3 reference videos** (using `claude-video /watch` or `rea-video` or extracted frames — NOT vague words like "cinematic" which #02 LABS warns produces generic wedding-video averages!).
3. **Write `notes/style-guide.md`** (colors hex, fonts/size, easing, transitions, cut rhythm, SFX pattern, and **what NOT to copy** — logos, exact text, character IP).
4. **Create `notes/plan.md` & WAIT for approval:** Table of `time | VO line | on-screen text (max 6 words) | animation | asset`.
5. **Build Draft 1:** Sync to exact Whisper/word timestamps; render via Remotion / HyperFrames / Three.js / Blender; check frames automatically (Playwright / `webapp-testing`).
6. **Targeted Fixes:** Attach timestamped screenshots → back up `draft1.mp4` → `draft1_backup.mp4` → apply *only* listed fixes → render `draft2.mp4`.
7. **Save Reusable Style Skill:** Distill rules + every Draft 1→2 fix into `notes/my-style-skill.md` (or `/learn`).

### B. 3D Previz & Character Continuity Pipeline
*(From #02 LABS, #03 Luv Sankhla, #04 Dana Does AI, #06 AI Madame)*
- **Block in 3D first (free, zero video-gen credit waste):** Use **Three.js** (`#02`), **Blender grey cubes / Director's Cut 3D** (`#03`), or **C++ previz** (`#06`) to test camera movement, angles, and timing *before* spending video-generation credits.
- **Character Sheet Rule (#04 Dana Does AI):** Always generate character sheets on a **neutral GRAY studio background** — pure white backgrounds make video models render characters looking flat/3D-plastic.
- **Scene Continuity Trick (#04):** Reuse the **last frame of the previous clip** + both **character sheets** + **location sheet** to keep positions, faces, and mansion/set layouts consistent across shots.
- **Shot-by-Shot Script Structure (#04):** Divide episodes into ~10-second beats, put camera shot at start, name characters explicitly, put dialogue in quotes, and repeat anti-mistake rules per segment.

### C. Multi-Agent Video Assembly (#16 Vaibhav Sisinty)
Split complex films across specialized roles:
- **Scene Director** (camera + lighting)
- **Sculptor** (`Three.js` + textured surfaces)
- **Voiceover Specialist** (`Edge TTS` free/no-account + **deliberately carving silence before the big moment**)
- **Preview Tester** (automated screenshot/frame inspection)

### D. Quota, Speed & Security Lessons
- **Save agent quota:** Attach **extracted keyframe images** instead of full heavy videos when analyzing references (`#08 Op Ai`); use lean `.md` style guides (`#13 Effecto Bhai`); start a fresh chat per task (`#07`).
- **Sound gap trap (`#17 Op Grow Ai`):** First AI draft often has **only VO and zero SFX/music** — always explicitly plan/layer BGM + SFX, and **a human must watch the final render WITH SOUND** because agents verify still frames, not live playback.
- **Cost/error reality (`#03 Luv Sankhla`):** Even with strong skills, ~450 of 1,000 credits went to AI mistakes, and raw heavy Blender renders can look "GTA 5 / peeled skin" or take hours unless optimized (Vaibhav #16 documented optimizing Blender Cycles from **15 hours → 26 minutes** using faster render settings).
- **Security warning (`#07 Sandip Guchait`):** Unknown free-token proxy sites may log prompts for up to 90 days or train models — **NEVER send private code, passwords, or client work** to unverified third-party free-token relays.

---

## 3. Complete 20-Video Index

| # | Video ID | Channel | Topic | Data Studied |
| :-: | :--- | :--- | :--- | :--- |
| 01 | `UkLl4K_pmTU` | Tech Burner | 10 paid software alternatives | Meta + desc |
| 02 | `8DVWyRjdcXA` | LABS | Opus 5.6 + Three.js 3D draft → cinema | **Full transcript (11k)** + chapters |
| 03 | `JRoPS5XafOQ` | Luv Sankhla | ISRO Film (Claude + Blender + Director's Cut 3D) | **Full transcript (18k)** + 22 links |
| 04 | `cyBPDu980lA` | Dana Does AI | Viral Micro Dramas (gray bg sheets + continuity) | **Full transcript (7.6k)** + chapters |
| 05 | `oQEvDLjP5IE` | Just Krrishh | Automated IG Carousels with Claude | Meta + desc |
| 06 | `gB4xkS5bilg` | AI Madame | 3D Animated Movie via C++ Previz + MCP | Meta + 18 chapters + desc |
| 07 | `W5GqSZr-dqw` | Sandip Guchait | Free AI token limits & privacy warning | Meta + full desc |
| 08 | `-SnBudno6D4` | Op Ai | Free Antigravity editing + frame quota trick | **Full transcript (7.3k)** |
| 09 | `2rINmtnMBDA` | TECH GPT | Antigravity + Remotion + HyperFrames + FFmpeg | **Full transcript (15.8k)** + repos |
| 10 | `w2prXlnrCA8` | Ayushman Pandita | Antigravity vs Claude editing realism & plagiarism rule | **Full transcript (8.8k)** |
| 11 | `cgJhHVz1Hqk` | Ajay K Meena | Free Antigravity Reel + Resolve templates | Meta + desc + Drive link |
| 12 | `p3NtjCf-4-4` | The AI Learning | 7 free skills (`faster-whisper`, `-14 LUFS`, Premiere XML) | Meta + 14 chapters + repos |
| 13 | `l6JhOLgqGiE` | Effecto Bhai | Grill Me, HyperFrames, Ponytail, `.md` style guides | Meta + desc + Doc link |
| 14 | `rxb1zHyatzU` | AbbyGraphy | Blender MCP + 3-gate workflow + Sketchfab GLB | Meta + desc |
| 15 | `VCtklFot0TE` | AI Biceps | Gemini Helium 7-job benchmark + Vox/paper-collage | Meta + 10 chapters + desc |
| 16 | `kgycqNmuw30` | Vaibhav Sisinty | 5 films, `/plan`, `/swarm`, `/learn`, Cycles 15h→26m | **Full transcript (31.8k)** + 20 ch |
| 17 | `nYTycTYaaTs` | Op Grow Ai | Skill zip analysis + audio/playback caveats | **Full transcript (7.1k)** |
| 18 | `JmR5zS42Bt8` | Goretska AI | 5 skills (`threejs`, `watch`, `rea-video`, etc.) + REAS | **Full transcript (22.4k)** + repos |
| 19 | `nhj8-xkTEHQ` | Tech Shutter | Complete 7-prompt Antigravity workflow (Hindi) | Meta + 16 chapters + **all 7 prompts** |
| 20 | `yIbWIwuZHjg` | Santhosh Kumar | Reference frame analysis → skill extraction → audio | **Full transcript (9.7k)** + chapters |

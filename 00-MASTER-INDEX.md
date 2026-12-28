# Creative Editing & Technical Post-Production — Master Index

> Single navigation hub for the entire verified library: **15/15 deep craft modules**, **101 live-verified active GitHub repos**, **64+ YouTube videos + 32/32 Instagram Reels/Posts studied**, **7 tested local Python scripts**, **24 studio `.wav` SFX**, and **13 installed global editing/filmmaking skills**.

---

## 1. Tested Local Scripts (`docs/creative-training/scripts/`)

| Script | What It Does | Verified Status |
| :--- | :--- | :---: |
| [audio_qc_master.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/audio_qc_master.py) | Two-pass FFmpeg `loudnorm` (`youtube`/`reels`/`ebu_r128`/`atsc_a85`, `pcm_s24le` or `aac 48kHz`) | `VERIFIED` (`-31.75` → `-14.05 LUFS`) |
| [ass_caption_burn_test.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/ass_caption_burn_test.py) | 9:16 `1080×1920` `libass` captions + 3-layer procedural SFX smoke test | `VERIFIED` (`3.000s`, `-15 LUFS`) |
| [video_qc_inspector.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/video_qc_inspector.py) | Read-only `ffprobe` VFR/color/audio check + LUFS preset + Waveform/Vectorscope PNG | `VERIFIED` (0 warnings) |
| [otio_roughcut_builder.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/otio_roughcut_builder.py) | `PySceneDetect` + `ffprobe` → `.otio` timeline JSON (Resolve-ready V1+A1 rough cut) | `VERIFIED` (3/3 scenes, `4.5s`) |
| [whisper_word_to_ass.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/whisper_word_to_ass.py) | `faster-whisper` / JSON word timestamps → 9:16 safe-zone active-word karaoke `.ass` | `VERIFIED` (7 events, `1080×1920`, `50,571 B`) |
| [auto_edit_pipeline.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/auto_edit_pipeline.py) | **Unified HITL runner:** `.otio` rough cut + `scope.png` + LUFS QC + optional `--transcribe` `.ass` + `pipeline_report.json` | `VERIFIED` (3 scenes, `4.5s`, `-21.75 LUFS`) |
| [hindi_tts_qa.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/hindi_tts_qa.py) | **Hindi/Hinglish TTS Pronunciation QA:** `caption_text` → phonetic `tts_text` (`ख़त्म`→`खतम`, `AI`→`ए आई`, rate `+10%`) + `faster-whisper` round-trip check | `VERIFIED` (`41,040 B`, `6.84s`, heard `"khatam"`) |

---

## 2. Installed Global Skills (`C:\Users\aditt\.gemini\config\skills\`)

13/13 verified non-empty `SKILL.md` files installed (0 collisions):
- **Core Suites:** `cinema-skill`, `motion-graphics-editor`
- **AI Film Kit (11):** `3d-previs`, `ai-film-director`, `character-sheet`, `cinematic-frames`, `film-edit`, `film-lut`, `film-motion`, `film-music`, `film-research`, `film-story`, `film-voice`

---

## 3. Verified Local CLI Stack

- `ffmpeg 9.1-full_build` + `ffprobe`
- `python 3.11.9` + `opentimelineio 0.18.1` + `auto-editor 31.13.0` + `scenedetect 0.7.4` + `faster-whisper 1.2.1` + `pedalboard 0.9.26` + `pydub 0.25.1` + `opencv-python 5.1.0.95`
- *Hardware:* NVIDIA RTX 5070 Laptop (8 GB VRAM) — currently `torch 2.16.0+cpu` (upgrade to CUDA intentionally before running heavy GPU Python AI models).

---

## 4. Foundations & Deep Extractions (Docs `01`–`18`)

| Doc | Focus |
| :--- | :--- |
| [01-open-source-creative-stack.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/01-open-source-creative-stack.md) | FOSS stack map & Mermaid pipeline |
| [02-human-editor-craft-playbook.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/02-human-editor-craft-playbook.md) | Rule of Six, restraint, genre matrix, client lens |
| [03-7-phase-training-roadmap.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/03-7-phase-training-roadmap.md) | 7-phase roadmap & honest capability matrix |
| [04-retention-hooks-and-captions.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/04-retention-hooks-and-captions.md) | 3s hooks, open loops, 9:16 safe zones, ASS captions |
| [05-workflow-qc-and-ffmpeg-recipes.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/05-workflow-qc-and-ffmpeg-recipes.md) | Folder hygiene, proxy workflow, FFmpeg recipes |
| [06-color-matching-and-grading-guide.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/06-color-matching-and-grading-guide.md) | 5-step grade order, skin protection, scopes |
| [07-comedy-sound-and-client-brief-templates.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/07-comedy-sound-and-client-brief-templates.md) | Frame-offset comedy, reverse-eng worksheet, client briefs |
| [08-phase7-portfolio-challenge-specs.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/08-phase7-portfolio-challenge-specs.md) | 3 scored portfolio briefs + 10-point rubric |
| [09-session5-audit-and-deep-research.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/09-session5-audit-and-deep-research.md) | Honest audit, creator breakdowns, commercial-safe SFX |
| [10-humanized-editing-indian-creators-vfx-motion.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/10-humanized-editing-indian-creators-vfx-motion.md) | Humanized pacing, 5 Indian creators, 6-step VFX chain |
| [13-20-youtube-videos-master-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/13-20-youtube-videos-master-study.md) | 20 YouTube videos metadata + 10 transcripts + 8 repos |
| [14-deep-dive-shot-director-reas-and-style-cloning.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/14-deep-dive-shot-director-reas-and-style-cloning.md) | `shot-director`, `rea-video`, `threejs-skills`, Modules A–F cloning |
| [15-full-transcript-master-secrets.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/15-full-transcript-master-secrets.md) | End-to-end 91k-char read of 5 top transcripts |
| [16-final-extraction-complete-gold.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/16-final-extraction-complete-gold.md) | Gap-closure pass + honest gated-content inventory |
| [17-inbox-kits-and-style-bible-master-index.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/17-inbox-kits-and-style-bible-master-index.md) | Full audit of inbox PDFs & ZIP kits |
| [18-ai-biceps-v2-hyperframes-and-verification.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/18-ai-biceps-v2-hyperframes-and-verification.md) | AI Biceps v2, T1–T7 palettes, 3-check verification rules |

---

## 5. Deep Apprenticeship Modules (`1–15` — All `DONE`)

- **Queue 1–9:** [11-apprenticeship-curriculum-queue.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/11-apprenticeship-curriculum-queue.md)
  - M1: [12-audio-mixing-intuition-and-dialogue-polish.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/12-audio-mixing-intuition-and-dialogue-polish.md)
  - M2: [19-module2-documentary-story-architecture.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/19-module2-documentary-story-architecture.md)
  - M3: [20-module3-cinematography-and-lighting-for-editors.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/20-module3-cinematography-and-lighting-for-editors.md)
  - M4: [21-module4-music-editing-and-scoring-craft.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/21-module4-music-editing-and-scoring-craft.md)
  - M5: [22-module5-advanced-color-science-and-look-dev.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/22-module5-advanced-color-science-and-look-dev.md)
  - M6: [23-module6-comedy-and-indian-meme-nuance.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/23-module6-comedy-and-indian-meme-nuance.md)
  - M7: [24-module7-thumbnail-and-design-psychology.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/24-module7-thumbnail-and-design-psychology.md)
  - M8: [25-module8-creative-direction-and-client-revisions.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/25-module8-creative-direction-and-client-revisions.md)
  - M9: [26-module9-agent-assisted-post-production.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/26-module9-agent-assisted-post-production.md)
- **Queue 10–15:** [27-advanced-curriculum-queue-10-15.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/27-advanced-curriculum-queue-10-15.md)
  - M10: [28-module10-brand-ad-and-commercial-breakdowns.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/28-module10-brand-ad-and-commercial-breakdowns.md)
  - M11: [29-module11-short-form-retention-engineering.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/29-module11-short-form-retention-engineering.md)
  - M12: [30-module12-3d-camera-choreography.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/30-module12-3d-camera-choreography.md)
  - M13: [31-module13-kinetic-typography-systems.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/31-module13-kinetic-typography-systems.md)
  - M14: [32-module14-podcast-multicam-editing.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/32-module14-podcast-multicam-editing.md)
  - M15: [33-module15-audio-branding-and-sfx-design.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/33-module15-audio-branding-and-sfx-design.md)

---

## 6. Autonomous Resource Hunt Vaults (38 Live-Verified Repos)

- **Round 1** (`openmotion`, `awesome-code-video`, `utility-dctls`, `matchering`, CC0 vault): [34-autonomous-hunt-round1-verified-vault.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/34-autonomous-hunt-round1-verified-vault.md)
- **Round 2** (`MatAnyone2`, `BiRefNet`, `RVM`, `upscayl`, `video2x`, `chaiNNer`, `REAL-Video-Enhancer`, `Manim`, `Theatre.js`, `whisper.cpp`, `F5-TTS`, `Kokoro`, `audio.cpp`): [35-autonomous-hunt-round2-vfx-upscale-voice.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/35-autonomous-hunt-round2-vfx-upscale-voice.md)
- **Round 3** (`CesiumJS`, `MapLibre`, `d3-geo`, `TopoJSON`, `Natural Earth`, `remotion-dev/skills`, `Penpot`, `Satori`, `Sharp`, `ImageMagick`, archival vaults): [36-autonomous-hunt-round3-maps-archives-design.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/36-autonomous-hunt-round3-maps-archives-design.md)
- **Round 4 — The Diamond Mine** (Kill Kling! Free local 8 GB bulk: `FramePack`, `MuseTalk 1.5`, `LatentSync 1.5`, `LivePortrait`, `EchoMimic`, `Wan2.1`, `LTX-Video`, `ComfyUI-GGUF`, `Chatterbox`, `IndicF5`, `Parler-TTS`): [37-diamond-mine-free-local-lipsync-i2v-8gb.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/37-diamond-mine-free-local-lipsync-i2v-8gb.md)
- **CodeWithHarry 24/7 AI Editor + Free GitHub RDP Truth Check** (`styles/` folder, Circle PIP, `incoming/→processed/` cron, why GitHub RDP fails vs RTX 5070 / Kaggle free T4): [38-cwh-24x7-ai-editor-and-free-cloud-rdp-truth.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/38-cwh-24x7-ai-editor-and-free-cloud-rdp-truth.md)
- **Zero-Laptop-Load Cloud GPU Playbook** (`QYYeU9UAAn0` — Free Kaggle `2× T4 = 32 GB VRAM`, ~30 hrs/wk, no card, Cloudflare Tunnel, smart workload split): [39-kaggle-free-32gb-gpu-zero-load-playbook.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/39-kaggle-free-32gb-gpu-zero-load-playbook.md)
- **CodeWithHarry Extracted Gold + 24 Studio SFX Vault** (`README_FOR_AI_EDITOR.md` anti-bloat rules, `timeline_edit_prompt.txt` continuous world, `d01–d09` tokens, 24 real `.wav` SFX in `sfx-pack/`): [40-cwh-assets-extracted-gold-and-sfx-vault.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/40-cwh-assets-extracted-gold-and-sfx-vault.md)
- **10 New YouTube Videos Master Study + 15 Live-Verified Repos** (`Open Jutsu`, `Handy`, `Nod`, **`ZONOS3-Mini` 43 langs / 2.4 GB / MIT**, `Open-Generative-AI`, `Paint a Plate`, `TRELLIS-Studio`, `RGBMocap`, `H3 Character Sheet`, `agents.md`/`spec.md` self-check): [41-10-new-youtube-videos-master-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/41-10-new-youtube-videos-master-study.md)
- **Ready-to-Paste Free Kaggle `2× T4` Notebook Guide** (`MuseTalk 1.5`, `LatentSync 1.5/1.6`, `FramePack`, `ZONOS3-Mini` — zero laptop load!): [free_32gb_musetalk_framepack.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/kaggle/free_32gb_musetalk_framepack.md)
- **Google Colab Free `T4 (15 GB)` Instant Start** (while new Kaggle account cools down `24–72h` — `FramePack` & `MuseTalk 1.5` ready-to-paste cells!): [free_colab_t4_quick_start.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/kaggle/free_colab_t4_quick_start.md)
- **44-Video Mega Study + 8 New Verified Repos (Total: 74) + Hindi/Hinglish TTS Pronunciation QA** (`VoiceStudio` 135k★, `GTAI-1/flow-mcp`, `mattpocock/skills` `grill-me`, `ytb-edit-kit`, `agy-byom`, `freellmapi`, `DESIGN.md` & quota-saving workflow, fixing `"ख़त्म"` → `"खतम"` + `faster-whisper` round-trip check): [42-44-videos-mega-study-and-tts-qa.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/42-44-videos-mega-study-and-tts-qa.md)
- **Deep Extraction Pass — `Leonxlnx/earshot` (Repo #75!), 8 Full Repo READMEs, 3 Google Docs & License Catches** (`earshot` 922 CPU SFX + listening ears, `VoiceStudio` CC-BY-NC commercial license catch + 38+ engines, `flow-mcp` 50 free credits/day + 0-credit parallel images, `copy-style`/`make-short`/`hook-machine` skills, `STUDIO-STATE.md` & `choices.html` workflow, 99 outbound URLs): [43-deep-extraction-earshot-gdocs-and-repo-gold.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/43-deep-extraction-earshot-gdocs-and-repo-gold.md)
- **Browser-Rescued Deep Study — 2 Google Drives + 5 Key HTTP-429 Videos (`v25, v27, v35, v38, v39` → `20/42` Full Transcripts!)** (Dan Buica spoken `"Editor, zoom in"` cues + auto-blur + Epidemic MCP, Damian free-plan ~50% quota benchmark, Mo.D Canva research doc, Vaibhav **`CosyVoice 3` green Commercial OK badge**, Nafay `C:` drive + external mic + `$500`→`"500 dollars"` gotchas): [44-browser-rescued-5-videos-and-drives.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/44-browser-rescued-5-videos-and-drives.md)
- **Browser-Rescued Batch 2 — Free AI Video Reality Check + VoiceStudio 19-Tool MCP (`v06, v09, v15, v16, v37, v40` → `26/42` Full Transcripts!)** (Clickbait busted: real caps for Digen/TAAFT/Flow/EndlessClip/AI Video Maker/ZSky/Free Upscaler + Meta AI ref consistency + **`CSM 1B` swap & `Stories → Autocast` + 19 MCP tools**): [45-browser-rescued-batch2.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/45-browser-rescued-batch2.md)
- **Browser-Rescued Batch 3 — Google Flow 7-Credit Math, YouTube Create, VideoGrid & FreeLLMAPI (`v01, v05, v08, v12, v17, v23` → `32/42` Full Transcripts!)** (`flowmusic.app` unlimited free MP3/WAV, YT Create 3-photo/900-char anti-spoiler tricks, `VideoGrid` 20/day Grok 1.5, honest `Kie`/`Miggo` caps, `FreeLLMAPI` + `agy-byom` pool): [46-browser-rescued-batch3.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/46-browser-rescued-batch3.md)
- **Browser-Rescued Batch 4 — BytePlus Seedance 2M/Model, `xKiro` Reality Check & Self-Audit Prompt (`v02, v11, v21, v22, v26` → `37/42` Full Transcripts!)** (`Seedance 1.5 Pro` 1080p/12s + Draft mode, self-audit skill-file check prompt, honest free-tier short-form quota): [47-browser-rescued-batch4.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/47-browser-rescued-batch4.md)
- **Browser-Rescued Final Batch 5 — `42/42` (`100%!`) Full Transcripts Complete (`v29, v31, v32, v34, v43`)** (PRISH `7.5` vs `9/10`, `48 kHz` `1,600`-sample/frame `10 ms`-fade pipeline spec, 3 quota-stretching rules, `Cartesia AI` Hindi TTS caution): [48-browser-rescued-batch5-final.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/48-browser-rescued-batch5-final.md)
- **Instagram 32/32 (`100%!`) Deep Craft Study + 11 New Live-Verified Repos (Total: `86`!):**
  - Batch 1 (`1–6`): [49-instagram-batch1-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/49-instagram-batch1-study.md)
  - Batch 2 (`7–12`): [50-instagram-batch2-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/50-instagram-batch2-study.md)
  - Batch 3 (`13–18`): [51-instagram-batch3-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/51-instagram-batch3-study.md)
  - Batch 4 (`19–25`): [52-instagram-batch4-study.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/52-instagram-batch4-study.md)
  - Final Batch 5 (`26–32`) + **Master Synthesis & Gated-Resource Checklist**: [53-instagram-batch5-final-and-master-synthesis.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/53-instagram-batch5-final-and-master-synthesis.md)
  - **DM Unlocked Gold (`19-page` Hindi lyrical film PDF + `9` new `Vibha-Ramprakash/*` repos → Total: `95`!):** [54-instagram-dm-unlocked-gold.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/54-instagram-dm-unlocked-gold.md)

# Deep Extraction Pass: `earshot`, 8 Full Repo READMEs, 3 Google Docs & Hidden Workflow Gold

> **Purpose:** The user rightly asked *"kya sach mein ganne ki tarah nichoda?"* — so we went back INSIDE every accessible GitHub repo, `SKILL.md`, license inventory, and public Google Doc extracted from the 44-video batch.
> **Verified Coverage:**
> - **8/8 full GitHub READMEs + recursive file trees** (`~211 KB` primary docs) read & audited
> - **3/3 public Google Docs** (`v22`, `v28`, `v29` — `18,757 chars`) extracted & read end-to-end
> - **6 deep skill/license docs** (`aek/copy-style`, `aek/make-short`, `aek/KINDS.md`, `ytb-research/hook-machine`, `VoiceStudio/model-inventory.md`, `Leonxlnx/earshot` README) fetched & read
> - **99 unique non-social tool URLs** catalogued from all 42 video descriptions
> - **1 NEW live-verified powerhouse repo discovered inside links (`Leonxlnx/earshot`):** Total verified active GitHub repos **`74 → 75`!**
> - **2 Google Drive folders** (`v20`, `v26`): returned 315–325 KB JS shell HTML with 0 static filename hits (need browser/login to list contents — honestly logged).

---

## 1. HUGE Hidden Discovery: [`Leonxlnx/earshot`](https://github.com/Leonxlnx/earshot) (Repo #75!)

Found hidden inside BOTH `Mohcen56/ytb-edit-kit` and `Mohcen56/ytb-research-skills` READMEs!

- **Live API Verified:** **`7,868★`** | **License:** `MIT` | **Last Push:** `2026-12-19`
- **What it solves:** Coding/AI agents are *deaf* — they can't hear rendered SFX or check audio mix quality. **`earshot` gives the agent both procedural SFX synthesis AND actual ears!**
- **Core Capabilities:**
  - **`earshot make` (CPU-only, NO GPU, NO model download):** 922 sound designs across 384 families (UI ticks, everyday foley, ambience beds, film/motion effects, drums, chip sounds, 3 music loops). 309 designs are learned from 692 public-domain recordings and rendered in code (`~350 MB` base install: `numpy`, `scipy`, `soundfile`, `soxr`, `numba`).
  - **`earshot build`:** Builds custom missing sounds from recorded parts via small JSON recipes (99-recipe cookbook included!).
  - **`earshot[listen,mcp]` (Optional Ears):** Downloads CLAP (`laion/larger_clap_general`) + AudioSet tagger (`MIT/ast-finetuned-audioset-10-10-0.4593`) — `~1.1 GB` download / `2.2 GB` disk — to **listen** to audio, check real-vs-synthetic quality, generate second-by-second soundtrack critiques, and rank best takes! Works on CPU (`torch 2.16.0+cpu` compatible).
  - **20-tool MCP server** + 2 agent skills (`npx skills add Leonxlnx/earshot`).
  - **Install note:** Install from GitHub (`pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`) — *NOT* `pip install earshot` (PyPI name belongs to another project!).

---

## 2. Critical License & Hidden Feature Catches Inside the 8 Repos

### A. [`debpalash/VoiceStudio`](https://github.com/debpalash/VoiceStudio) (`135,787★`, AGPL-3.0, pushed `2026-12-26`)
- **⚠️ HUGE COMMERCIAL LICENSE CATCH** (from `docs/licensing/model-inventory.md`):
  - The desktop app itself is AGPL-3.0, **BUT model weights have SEPARATE licenses!**
  - **Default `OmniVoice`, `OmniVoice-GGUF`, `NLLB`, and `Llama-OuteTTS` weights are `noncommercial` (`CC-BY-NC`)!**
  - **`Fish Audio Drama 3 GGUF`** (inline laughter/whispers) is `fish-audio-community-license-v1.0` (`noncommercial`, 15.88–23.87 GiB).
  - Always check **Model Manager → license badge** before using any voice model on paid client work!
- **Hidden Built-In Engines (38+!):** Not just voice cloning — also includes:
  - **`ace-music-flash`** — local instrumental tracks & songs (**Music → Make Music**)
  - **`moss-soundeffect`** — local sound effect generation!
  - **`moss-tts-nano`**, `moss-tts-v15`, `qwen3-tts`, `cosyvoice-gguf` (Vulkan support!), `gpt-sovits`, `kittentts`, `pockettts`, `supertonic3`, `voxcpm2`, `indextts`, `sherpa-onnx`, `faster-whisper-isolated`, `nemo-parakeet`, `moonshine`
- **Bonus Automation:** Built-in **MCP server**, local REST API, **watch folders**, and 2 skills (`npx skills add debpalash/VoiceStudio`).

### B. [`GTAI-1/flow-mcp`](https://github.com/GTAI-1/flow-mcp) (`1,633★`, ISC, pushed `2026-12-18`)
- **Free Quota Gold:** Every Google account gets **50 free credits/day** in Google Flow!
  - **Stills = 0 credits.**
  - **`flow_agent_images`:** up to **50 images in parallel at 0 credits**, downloaded as one ZIP of originals!
  - **360p video = ~10 credits / 10s** (720p costs ~3× more). Built-in **`max_credits` hard cap** reads Flow's quote first and skips anything over budget.
- **Hidden Built-In Free Local Studio (`npm run studio` → `http://127.0.0.1:8787`):**
  - **Local Kokoro TTS** (`flow_narrate`, 28 English voices, 0 credits, ~500 MB one-time download)
  - **Local `whisper.cpp` captions** (`flow_captions`, ~100 languages, 5 styles, 0 credits)
  - **`flow_techniques`:** **39 built-in film-technique prompt presets** (camera moves, product shots, transitions!)
  - **`flow_continue`:** Uses Flow's Agent mode to do *both* last-frame start + character reference locked together (normal composer only allows one!).
- **Honest Windows Caveat:** Author built/tested on macOS; Windows support is written but untested by author. Keep folder **out of OneDrive-synced folders** (e.g., use `C:\Users\<you>\flow-mcp`). Display must stay awake (drives real Chrome via CDP at human pace, 25–70s delay).

### C. [`Itsme23476/antigravity-edit-kit`](https://github.com/Itsme23476/antigravity-edit-kit) (MIT fork of `Mohcen56/ytb-edit-kit`)
Has **6 reusable skills** (`copy-style`, `design-system`, `script-and-audio`, `edit`, `make-short`, `about-me`):
- **`copy-style` (`tools/copy_style.py`):** Measures 3 reference videos with FFmpeg — **median visual-change gap, `max_hold` (90th percentile), color area weights, zoom/punch-in delta, hard cuts vs dissolves, SFX-on-cut ratio (within 0.12s vs random baseline), and music bed quietest-10% level** — outputs `brand/design.json` + `brand/design.md` with **zero design questions**.
- **`make-short` (`tools/make_short.py`):** Picks top 6 full-sentence 30–45s windows (busiest visual changes first), builds a 9:16 vertical Short with max 3-word active-word captions in brand accent color inside YouTube Shorts safe area.
- **Free-Plan Mode in `edit`:** Built-in shot kinds first → storyboard before render → 1 render per version → short test edit first.
- **Honest caveat:** `setup-windows.ps1` is untested on Windows by the author.

### D. [`Mohcen56/ytb-research-skills`](https://github.com/Mohcen56/ytb-research-skills) (`188★`, MIT, pushed `2026-12-12`)
11 research skills (`research`, `analyse`, `about-me`, `bullseye`, `channel-analysis`, `outlier-pulse`, `breakout-detector`, `hook-machine`, `script`, `study`, `video-breakdown`) + 4 Python tools (`yt.py`, `reel_fetch.py`, `thumbs.py`, `script_check.py`).
- **`hook-machine` golden rules:**
  - Source winners with **outlier ≥ 2×** channel average.
  - Extract exact first **15–20s** (~40 words), thumbnail text, and title.
  - First line **names a tension the viewer already feels** — zero greeting, zero *"in this video"*, zero answer giveaway.
  - **Title + Thumbnail + Hook complement** — never repeat word-for-word.
  - Visual change within **first 2 seconds**; hook readable on-screen.
  - `script_check.py` catches weak openers, AI-sounding phrases, and overly long sentences!

### E. [`mattpocock/skills`](https://github.com/mattpocock/skills) (`357,698★`, MIT, pushed `2026-12-23`)
Key composable skills (split into **user-invoked** orchestrators + **model-invoked** reusable disciplines):
- **`grill-me` / `grilling`:** Interview relentlessly until every design branch is resolved — kills misalignment.
- **`grill-with-docs`:** Builds shared project `GLOSSARY.md` + ADRs inline (reduces agent verbosity & token spend!).
- **`diagnosing-bugs`:** Feedback-loop-first bug isolation (`red → minimize → hypothesize → instrument → fix → regression test`).
- **`writing-for-agents`:** How to write crisp `SKILL.md` / `AGENTS.md` pointer docs.

### F. [`minhdevtry/agy-byom`](https://github.com/minhdevtry/agy-byom) (`356★`, MIT) & [`tashfeenahmed/freellmapi`](https://github.com/tashfeenahmed/freellmapi) (`69,111★`, MIT)
- **`agy-byom`:** Local gateway (`127.0.0.1:24180`), no binary patching, SHA-256 verified installer, unlocks custom models + Orchestrator/`/swarm` on free tiers (note: `agy-byom` plugin is already installed in this session).
- **`freellmapi`:** Aggregates 87 free providers / 1,313 endpoints behind one `/v1` gateway with AES-256-GCM local key storage, sticky sessions, optional prompt compression, and **`fusion` multi-model synthesis**.
  - **Strict rule:** Use for public/experimental prompts only — **never** send client scripts, private business data, or secrets through free third-party API tiers.

---

## 3. Gold Extracted from the 3 Public Google Docs (`18,757 chars`)

### Doc 1 — `v28` (`Mr Prompt`, `13,599 chars`): Complete 7-Phase Studio Setup Architecture
Reusable operating standards we can steal directly into our own editing workflow:
1. **Never guess** — max 4 numbered questions per batch, always mark recommended option.
2. **Visual choices via `choices.html`** — never describe fonts/palettes/captions only in words; render A/B/C side-by-side in a local HTML preview page!
3. **Persistent `STUDIO-STATE.md`** — records completed phases, user choices, and file paths so crashes/quota resets resume instantly.
4. **`notes/editing-rules.md`** — every user revision note becomes a **dated permanent rule** (e.g. `"2026-12-26: never let TTS swallow nukta clusters — write खतम"`).
5. **Copy STYLE, never CONTENT** — zero reference footage/voice/music/logos in final output.
6. **Quota-saving rule:** Sample reference videos smartly (key frames + scene changes, never every frame), render locally with HyperFrames (0 AI quota!).
7. **2-skill core install pattern:** HyperFrames core 6 skills + `mattpocock/skills` (`grill-me`, `grilling`).

### Doc 2 — `v22` (`Nandini Shukla`, `2,494 chars`): 4-Stage Cut-Plan-First Gate
- Always keep folder layout: `input/ · reference/ · broll/ · assets/ · output/`.
- **Mandatory Cut-Plan approval** before rendering: list every removed segment, B-roll slot, and graphic cue first.

### Doc 3 — `v29` (`PRISH`, `2,664 chars`): Screenshot-Targeted Revision Pattern
- Upload exact flawed frame screenshots to chat and give surgical fix rules (e.g., *"no black screen while motion graphics run; keep face cam anchored at bottom"*).

---

## 4. Extra Tools Found in 99 Non-Social Description URLs

*(Not yet tested/verified — flagged as leads for future research if needed)*
- **Free / Browser Video & Upscale Leads:** `https://free.upscaler.video`, `https://flow.google.com`, `https://www.flowmusic.app`, `https://aivideomaker.ai`, `https://endlessclip.com`, `https://zsky.ai`
- **Alternative Code/AI NLEs:** `https://www.diffusion.studio`, `https://zylcut.com`, `https://chatcut.io/antigravity`, `https://vidrender.com`
- **Music MCP (paid sub):** `https://www.epidemicsound.com/a/mcp-service/mcp`
- **Creators' Prompt Pages:** `https://gargprotocol.vercel.app/`

*(Affiliate/Skool/course/temp-mail links ignored cleanly.)*

---

## 5. Rescued YouTube Transcripts (`v03, v33, v41` — Total Full Transcripts: `15/42`)

Polite retry (`retry_30_captions.py`) recovered **3 more full transcripts**; the remaining **27** are still actively rate-limited by YouTube (`HTTP 429`) and are honestly kept as metadata-only:

- **`v03` (`Code With Yousaf`, `uCNA2-fYUU4`, 6.8 KB):** Demonstrates `apinex.bond` third-party free proxy claiming 1M tokens/day resetting `00:00 UTC`. **Same strict privacy rule as `freellmapi`:** never send client scripts, private business data, or secrets through free third-party LLM proxies.
- **`v33` (`Decode x Raj`, `BW8PDW2iw6U`, 6.5 KB):** Reinforces the exact Antigravity free workflow: 3–5 reference videos → `Grill the Style` + `Grill Me` → folder-based raw clip edit → 2–3 min pre-edit clarifying questions → **screenshot-based targeted fix loop** (no re-edit from zero!).
- **`v41` (`WsCube Tech`, `eEloXfvrmgU`, 12.2 KB) — HUGE HINDI TTS UPGRADE:** **Google AI Studio `Gemini Flash TTS`** (`3.1 Flash TTS Preview` in captions) gives free expressive Hindi/English narration with **Scene Context + Speaker Pitch/Tone + Multi-Speaker Podcast Dialogue blocks + Pace control** (natural vs rapid-fire) — great direct upgrade over `edge-tts` `hi-IN-SwaraNeural` when expressive human modulation is needed!

**Final Honest 44-Video Coverage Tally:**
- **2** already studied in Docs `13/15` (`7mjAgX6Bxvg`, `VCtklFot0TE`)
- **42/42** metadata, descriptions, chapters & 99 non-social links extracted
- **15/42** full spoken transcripts downloaded & read **100% end-to-end** (`v03, v04, v07, v10, v14, v19, v20, v24, v28, v30, v33, v36, v41, v42, v44`)
- **27/42** still HTTP `429` on YouTube captions (cannot read spoken audio without cookies/later retry)
- **8/8** GitHub READMEs + trees read + **6** inner SKILL/license docs read + **`Leonxlnx/earshot`** discovered & verified (**75 active GitHub repos total!**) + **3/3** public Google Docs extracted (**`18,757 chars`**).


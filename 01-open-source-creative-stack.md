# Open-Source Creative, Editing & Workflow Stack

> Verified research inventory — prioritizes free and open-source tools.
> Status tags: **`LOCAL`** (verified installed), **`SKILL-ONLY`** (Antigravity skill doc present; runtime not verified), **`NEEDS-INSTALL`** (not installed locally yet).

## 1. Local Environment Snapshot (Verified)

| Tool | Status | Path / Version |
| :--- | :--- | :--- |
| `ffmpeg` | `LOCAL` | `ffmpeg-9.1-full_build` (WinGet `Gyan.FFmpeg`) |
| `ffprobe` | `LOCAL` | `ffmpeg-9.1-full_build` (WinGet `Gyan.FFmpeg`) |
| `python` | `LOCAL` | `C:\Program Files\Python311\python.exe` |
| `node` / `npm` | `LOCAL` | `C:\Program Files\nodejs\` |
| `git` | `LOCAL` | `C:\Program Files\Git\cmd\git.exe` |
| `blender` | `NEEDS-INSTALL` | Not found on `PATH` |
| `auto-editor` | `NEEDS-INSTALL` | Not found on `PATH` |
| `scenedetect` | `NEEDS-INSTALL` | Not found on `PATH` |

---

## 2. Video Editing, Programmatic Motion & VFX

| Tool | Repo / Source | License | Role | Status |
| :--- | :--- | :--- | :--- | :--- |
| **FFmpeg** | `FFmpeg/FFmpeg` | LGPL/GPL | Core muxing, transcoding, filtergraphs, loudness normalization, trimming | `LOCAL` |
| **Remotion** | `remotion-dev/remotion` | Source-available (free ≤3 people; commercial >3) | React/TS programmatic video, kinetic typography, templates | `SKILL-ONLY` (`remotion-video-engine`) |
| **Motion Canvas** | `motion-canvas/motion-canvas` | MIT | Generator-based TS vector animation + `@motion-canvas/ffmpeg` exporter | `SKILL-ONLY` (`motion-canvas-animator`) |
| **Blender** | `blender.org` | GPL | 3D VFX, tracking, particle sims, compositor, VSE, Python scripting | `NEEDS-INSTALL` |
| **Natron** | `NatronGitHub/Natron` | GPL | Nuke-style node-based digital compositing, roto, keying | `NEEDS-INSTALL` |
| **Kdenlive** | KDE GitLab | GPL | Multi-track NLE (MLT), proxy workflows, Whisper subtitle integration | `NEEDS-INSTALL` |
| **Shotcut** | `mltframework/shotcut` | GPL | Lightweight FFmpeg-native cross-platform NLE | `SKILL-ONLY` (`shotcut-mlt-compositor`) |

---

## 3. Video Automation & Timeline Interchange

| Tool | Repo | Role | Status |
| :--- | :--- | :--- | :--- |
| **OpenTimelineIO** | `AcademySoftwareFoundation/OpenTimelineIO` | Universal JSON editorial timeline API/interchange across NLEs | `NEEDS-INSTALL` |
| **Auto-Editor** | `WyattBlue/auto-editor` | Silence/motion dead-space rough cutting (`--margin`, `--edit audio:threshold=...`) | `NEEDS-INSTALL` |
| **PySceneDetect** | `Breakthrough/PySceneDetect` | Visual cut/scene detection with native `save-otio` export | `NEEDS-INSTALL` |

---

## 4. Color Science, Grading & Film Emulation

| Tool | Repo | Purpose |
| :--- | :--- | :--- |
| **AgX-Resolve** | `sobotka/AgX-Resolve` | Troy Sobotka's AgX picture formation DCTLs for DaVinci Resolve |
| **Blender-AgX-Resolve** | `EaryChow/Blender-AgX-Resolve` | Fork matching Blender's AgX directly in Resolve without extra pre-transforms |
| **PixelManager** | `Joegenco/PixelManager` | OpenColorIO config bundling AgX, Filmic, OpenDRT, print emulation |
| **OpenColorIO-Config-ACES** | `AcademySoftwareFoundation/OpenColorIO-Config-ACES` | Official production ACES 1.3 / 2.0 OCIO configs |
| **ACESLooks** | `priikone/aces-looks` | Open-source ACEScc/ACEScct Look Modification Transforms (LMTs) |
| **CIEtoFilm** | `electronsjourney/CIEtoFilm` | Spectral negative film emulation DCTL for Resolve |

---

## 5. Audio Mastering, AI Restoration & Upscaling

| Tool | Repo | Purpose | Status |
| :--- | :--- | :--- | :--- |
| **Pedalboard** | `spotify/pedalboard` | Programmatic Python audio FX (EQ, compression, reverb, VST3/AU) | `SKILL-ONLY` (`pedalboard-studio-mastering`) |
| **WhisperX** | `m-bain/whisperX` | Fast ASR + word-level timestamps + speaker diarization | `SKILL-ONLY` (`whisperx-word-timestamps`) |
| **Demucs** | `facebookresearch/demucs` | Hybrid spectrogram/waveform stem separation (`htdemucs`) | `NEEDS-INSTALL` |
| **DeepFilterNet** | `Rikorose/DeepFilterNet` | Lightweight neural speech denoising & de-reverb (Python/Rust) | `NEEDS-INSTALL` |
| **Real-ESRGAN** | `xinntao/Real-ESRGAN` | Blind super-resolution video/image restoration | `NEEDS-INSTALL` |
| **ComfyUI** | `comfyanonymous/ComfyUI` | Node-based local AI pipeline orchestrator (upscale, RIFE, Demucs) | `NEEDS-INSTALL` |

---

## 6. Image, Vector Design & Mind Mapping / Planning

| Category | Tools | License / Notes |
| :--- | :--- | :--- |
| **RAW Photo Grading** | **Darktable** (`darktable-org/darktable`), **RawTherapee** (`Beep6581/RawTherapee`) | GPL — non-destructive Lightroom alternatives |
| **Raster / Illustration** | **Krita** (KDE) | GPL — GPU-accelerated painting, brushes, concept art |
| **Vector / Typography** | **Inkscape** (GitLab) | GPL — SVG, logos, scalable illustrations |
| **Whiteboarding** | **Excalidraw** | MIT — hand-drawn wireframes, architecture, brainstorming |
| **Markdown Mind Maps** | **Markmap** | MIT — compiles Markdown outlines to interactive SVG mind maps |
| **Diagrams-as-Code** | **Mermaid** | MIT — flowcharts, sequences, state diagrams versioned in Git |
| **Local Knowledge Hubs** | **Logseq** (AGPL-3.0), **Obsidian** (source-available, free personal) | Bidirectional graphs, Canvas, Excalidraw/Markmap plugins |

---

## 7. Recommended Integrated Open-Source Pipeline

```mermaid
flowchart LR
    Raw["Raw Footage & Audio"] --> Cut["Auto-Editor / PySceneDetect"]
    Cut --> OTIO["OpenTimelineIO (.otio)"]
    Raw --> AudioAI["Demucs + DeepFilterNet"]
    AudioAI --> Master["Pedalboard / FFmpeg (-14 LUFS)"]
    Raw --> Align["WhisperX (Word Timestamps)"]
    Align --> Motion["Remotion / Motion Canvas"]
    OTIO --> NLE["Kdenlive / Shotcut / Resolve"]
    Master --> NLE
    Motion --> NLE
    NLE --> Final["FFmpeg Final QC & Export"]
```

## 8. Integration Priority Roadmap

1. **Immediate (Zero install):** Build reusable FFmpeg/ffprobe QC + `-14 LUFS` loudness recipes and `remotion` / `motion-canvas` templates on the existing Node/Python/FFmpeg stack.
2. **High-value Python installs (next session, with user approval):** `pip install opentimelineio auto-editor scenedetect pedalboard` to unlock frame-accurate non-destructive rough cuts.
3. **Optional heavy creative installs:** DaVinci Resolve (free) or Kdenlive + `EaryChow/Blender-AgX-Resolve` DCTLs for color grading; Blender/Natron for 3D & VFX.

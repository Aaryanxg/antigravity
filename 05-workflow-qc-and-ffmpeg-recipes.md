# Professional Workflow, QC Checklist & Verified FFmpeg Recipes

> Session 2 Playbook — Phase 6 (Speed, Hygiene, Consistency, Technical QC)
> All listed FFmpeg filters verified present on local `ffmpeg-9.1-full_build`.

---

## 1. Master Project Folder Structure

```text
YYYY-MM-DD_ClientName_ProjectName/
├── 01_DOCS/          # Scripts, briefs, release forms, notes
├── 02_FOOTAGE/       # Unedited camera dumps (keep original card structure)
│   └── Day_01/A_Cam/
├── 03_AUDIO/         # Multitrack WAV, Scratch VO, SFX & licensed music
├── 04_ASSETS/        # Logos, graphics, fonts, stock, LUTs (.cube)
├── 05_PROJECTS/      # .drp / .kdenlive + Auto-Saves/ + Exports/
├── 06_PROXIES/       # Low-res offline editing proxies (matching names)
└── 07_DELIVERABLES/  # Final masters, social cuts, .ass/.srt, OTIO/XML
```

### Naming Conventions (No Spaces, No `FINAL_v2_FINAL`)
- **Footage:** `YYMMDD_Scene_CamID_Clip#` (keep raw card names when possible)
- **Audio:** `YYMMDD_Source_Take#`
- **Timelines:** `ProjectName_CutType_v01`
- **Deliverables:** `ProjectName_Platform-Res_Aspect_YYMMDD` (e.g., `CafeAd_YT-4K_16x9_261225.mp4`)

---

## 2. Proxy Workflow

- **DaVinci Resolve:** Set *Master Settings → Proxy Format* (`ProRes Proxy` / `DNxHR LB`) → Media Pool → right-click → *Generate Proxy Media* → toggle via *Playback → Proxy Handling*.
- **Kdenlive:** *Settings → Configure Kdenlive → Proxy Clip* (640×360 or 1280×720 MJPEG/MP4) → right-click clip → *Proxy Clip*. Automatically relinks originals on export.

---

## 3. Pre-Export QC Checklist

### Technical
- [ ] Resolution & frame rate match delivery spec.
- [ ] Loudness verified (`-14 LUFS` YouTube/Web, `-14 to -16 LUFS` Reels/TikTok, `-23 LUFS` EBU R128, `-24 LKFS` ATSC A/85).
- [ ] Zero offline media, black frames, or missing fonts.
- [ ] Zero audio clicks/pops at cut boundaries (add micro-crossfades).
- [ ] Color space conformed (Rec.709 / sRGB); no unintended highlight/shadow clipping.

### Creative & Legal
- [ ] Spelling checked on all lower thirds, titles, and captions.
- [ ] Lip-sync verified head-to-tail (watch for drift on VFR phone clips).
- [ ] Music, stock footage, and fonts licensed for distribution channel.

---

## 4. Verified Local FFmpeg Recipes

All filters below were verified in your local `ffmpeg-9.1-full_build` (`loudnorm`, `ebur128`, `sidechaincompress`, `lut3d`, `colorbalance`, `haldclut`, `ass`, `subtitles`, `vidstabdetect`, `vidstabtransform`).

### A. Two-Pass Loudness Normalization (Automated Script)
Use the tested helper script: [audio_qc_master.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/audio_qc_master.py)

```powershell
python "docs/creative-training/scripts/audio_qc_master.py" input.mp4 --preset youtube --measure-only
python "docs/creative-training/scripts/audio_qc_master.py" input.mp4 --preset youtube --output mastered.mp4
```

### B. Music Ducking Under Voiceover (`sidechaincompress`)
```powershell
ffmpeg -i voice.wav -i bgm.mp3 -filter_complex "[0:a]highpass=f=85,asplit=2[v_main][v_sc];[1:a]volume=0.35[bgm];[bgm][v_sc]sidechaincompress=threshold=0.03:ratio=5:attack=12:release=260[ducked];[v_main][ducked]amix=inputs=2:duration=first[out]" -map "[out]" mixed.wav
```

### C. Color Balance + 3D LUT (`.cube`) + Burned ASS Captions
```powershell
ffmpeg -i in.mp4 -vf "colorbalance=rs=0.03:bs=-0.02,lut3d=look.cube,ass=captions.ass" -c:v libx264 -crf 18 -preset medium -c:a copy out.mp4
```

### D. Two-Pass Video Stabilization (`vidstab`)
```powershell
ffmpeg -i shaky.mp4 -vf "vidstabdetect=shakiness=5:accuracy=15:result=transforms.trf" -f null -
ffmpeg -i shaky.mp4 -vf "vidstabtransform=input=transforms.trf:smoothing=10:zoom=0:crop=black" -c:v libx264 -crf 18 stable.mp4
```

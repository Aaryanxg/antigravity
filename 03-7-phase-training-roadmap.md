# 7-Phase Creative Editing Mastery Roadmap

> Honest framing: Reading theory and building a playbook ≠ mastering a craft.
> Mastery requires **repeated hands-on editing, frame-by-frame analysis, critique, and iteration**.

---

## Phase Breakdown & Current Status

| Phase | Focus Area | Current Status | Next Practical Drill |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Editing fundamentals & human editor mindset (Rule of Six, blink theory, J/L cuts, restraint) | Theory studied & documented | Re-cut a 60s talking-head clip **without** effects — only cut placement + J/L-cuts |
| **Phase 2** | Genre-specific editing & storytelling (8 genres + client-persona adaptation) | Structures mapped | Cut the *same* 90s raw footage 2 ways: Documentary vs. Commercial Reel |
| **Phase 3** | Creativity, memes, humor & engagement (timing, Rule of Three, Edgar Wright visual comedy, restraint rules) | Patterns, scene worksheet & client brief templates saved (`07-comedy-sound-and-client-brief-templates.md`) | Analyze 3 comedy scenes frame-by-frame; log exact cut-frame offset vs. punchline |
| **Phase 4** | Color theory, correction & grading (ACES/AgX, scopes, vectorscope I-Line, false color, shot matching) | 5-step order, genre palettes & FFmpeg scope/LUT commands saved (`06-color-matching-and-grading-guide.md`) | Practice balancing 5 mismatched clips purely by scopes before creative look |
| **Phase 5** | Motion graphics, VFX, animation & sound design (Remotion, Motion Canvas, SFX layering, −14 LUFS) | Two-pass loudness CLI (`audio_qc_master.py`) + 9:16 ASS caption & 3-layer SFX script (`ass_caption_burn_test.py`) verified | Test on real footage in `luxury-real-estate-ad` / `moonshot-captions` / `ra-birthday-edit` |
| **Phase 6** | Professional workflows, speed, consistency & QC (OTIO, auto-editor, PySceneDetect, folder/proxy hygiene) | Folder/naming/proxy/QC guide (`05`) + automated read-only QC & scope inspector (`video_qc_inspector.py`) verified | Optional: install `opentimelineio`/`auto-editor`/`scenedetect` if approved |
| **Phase 7** | Practical editing challenges & portfolio execution | 3 challenge briefs + 10-point scoring rubric saved (`08-phase7-portfolio-challenge-specs.md`) | Execute Challenges 1–3 on real user-supplied footage |

---

## Honest Capability Matrix (Right Now)

### Can Apply Practically Today
- Structuring story arcs, hooks, AIDA ads, and client-specific edit briefs.
- Evaluating rough cuts conceptually against Rule of Six, eye-trace, J/L-cuts, and restraint rules.
- Reviewing where memes/effects help vs. hurt emotional pacing.
- Writing and executing **FFmpeg / ffprobe** commands locally (trimming, audio mixing, loudness measurement/normalization to `-14 LUFS`, subtitles, compression).
- Building programmatic motion graphics blueprints and React/TS code (**Remotion / Motion Canvas**) when project deps are installed.
- Organizing research, shot lists, and editorial pipelines via **Mermaid** diagrams and Markdown checklists.

### Requires Additional Training & Hands-On Practice
- **Frame-level visual taste:** Judging micro-timing (1–3 frames) on real motion/comedy requires inspecting rendered video frames & audio waveforms repeatedly.
- **Direct visual color grading:** Cannot judge final monitor aesthetics reliably without real color-calibrated viewing/scope inspection on actual footage.
- **Interactive NLE execution:** `blender`, `auto-editor`, `scenedetect`, `opentimelineio`, `Demucs`, `DeepFilterNet`, and `Real-ESRGAN` are **not installed** locally yet.
- **Original signature style:** Develops only through producing, critiquing, and iterating real portfolio pieces over time.

---

## Recommended Daily Training Cadence

- **Recommended dose:** **45–60 minutes/day** (or two focused **30-minute** blocks).
  - **15 min:** Reverse-engineer 1 great scene (log every cut timestamp, audio lead/lag, music drop, color mood, and *why* it works).
  - **25–30 min:** Hands-on execution on real footage or a programmatic FFmpeg/Remotion/audio exercise.
  - **10 min:** Honest critique — remove 3 unnecessary cuts or effects, verify audio loudness, log 1 takeaway in `docs/creative-training/`.
- **Why not cram?** Quality of editorial judgment comes from spaced repetition and critical listening/watching, not volume of tutorials consumed.

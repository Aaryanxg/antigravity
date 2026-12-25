# Final Extraction Gold — Closing All Remaining Gaps from 20 Videos

> **100% Honest Inventory of What Was Extracted vs. Gated:**
> - **Fully extracted & studied:** All 20 video metadata/chapters/descriptions/links; **7 full end-to-end transcripts** (`#02, #03, #04, #09, #16, #17, #18`) + keyword analysis of `#08, #10, #20`; **5 GitHub repos** (`rea-video`, `claude-video`, `cinematic-skills` incl. `SKILL.md` + `cheat-sheets.md` + `review.md`, `threejs-skills` incl. `threejs-lighting/SKILL.md`, `directors-cut-3d` README/GUIDE); **2 public Google Docs** (`goretska_REAS`, `effecto_workflow` 22 KB); **2 public pages** (`abbygraphy_blog`, `vaibhav_playbook` Steps 1–2).
> - **Honestly NOT accessible without user signup/gates:** Chapters 3–11 of Vaibhav's PDF (email sign-up gated), Telegram-only zip packs (`Op Ai`, `Op Grow Ai`, `Santhosh Kumar`), paid Whop communities, and YouTube 429-blocked captions on `#01, #05, #06, #07, #11, #12, #13, #14, #15, #19`.

---

## 1. AbbyGraphy 3-Gate Token-Safe 3D Workflow
- **Why direct celebrity/character prompts fail:** AI doesn't know exact 3D anatomy → download a real **`.GLB`** from **Sketchfab** (filter: *Downloadable*), put in `Assets/`, tag `@modelname`.
- **Verify bridge first:** Ask *"Say yes if Blender MCP is connected"* before sending heavy prompts.
- **3 Gates:**
  1. **Gate 1:** VO + storyboard strip (minimal tokens) → approve pacing & script.
  2. **Gate 2:** 10–30s preview blast in Blender **Eevee** → verify camera & timing.
  3. **Gate 3:** Final HD shot-by-shot Eevee render (**0 extra AI tokens**).
- **Pop-up polish trick:** Add 1 subtle **Rotation keyframe** + **Motion Blur ON** so logos/cards pop smoothly.

---

## 2. `shot-director` Shot & Sequence Failure Checklist (`review.md`)

### Shot-Level Failures
1. Too many moves inside one short shot (collapse to 1 main move; cut for the rest).
2. Subject & camera fighting each other (specify distance hold, e.g., *"hold 2m, subject size constant"*).
3. Direction with no start/end condition (*"pan right"* drifts forever).
4. Mixing dolly/push with zoom unintentionally.
5. Every shot moving (constant motion kills the reference point — static shots make moves hit harder).
6. Device name with no route (*"drone shot"* without height/direction/speed/stop).
7. Random handheld shake (use *"slight footstep bob, restrained breathing drift"*).
8. Hero's full face/body inside POV (only hands/feet/sleeves unless there's a mirror).
9. FPV with no waypoints (give 3–4 waypoints).
10. Dolly zoom without *"head-and-shoulders size constant, centered"*.
11. Long take that sneaks in a cut (state *"single continuous shot, no cuts, no teleporting"*).

### Sequence-Level Failures
- Screen direction flips between clips
- No establishing geography before action
- No scale reference in wide shots (add person/vehicle/window)
- Flat rhythm (identical shot lengths — tighten toward climax, hold before reveal)
- No still moment before biggest beat
- Decoration shots that change nothing (cut them)
- Cuts/titles landing off-beat in music-led edits
- Frame 0 unusable as cover thumbnail

---

## 3. Practical AI-Editing Gotchas (`#09 TECH GPT` & `#17 Op Grow Ai`)
- **Read defaults carefully:** Never auto-click recommended format (e.g., vertical 9:16 vs 16:9 YouTube!).
- **5 Design Reference Photos Pass (`#17`):** Keep the exact same VO & timing from Draft 1, then drop 5 visual inspiration photos (glass cards, neon, phone mockups) to jump from plain → polished.
- **Logo contrast check (`#09`):** Always visually check if logos/text blend into the background on rendered frames.
- **Stuck / busy model:** Close stuck execution and re-run cleanly (`#09`).
- **Repeated-word detection (`#17`):** Have the agent flag accidental duplicate spoken phrases in VO and trim non-destructively (never mutate raw audio).

---

## 4. `threejs-lighting` r188 Engineering Rules (For Code-Driven 3D)
- **3 shadow switches required:** `renderer.shadowMap.enabled = true`, `light.castShadow = true`, `mesh.castShadow = true` / `floor.receiveShadow = true`.
- **Default directional shadow box is only `±5 units`** — widen `left/right/top/bottom` + `updateProjectionMatrix()` or outer objects lose shadows silently.
- **Fix shadow acne:** `shadow.normalBias = 0.02`, `shadow.bias = -0.0001`.
- **Physical units:** `PointLight` / `SpotLight` use **candela** with inverse-square falloff (`80–1000`, NOT `1`).
- **Performance:** Toggle lights via `intensity = 0` at runtime (don't add/remove lights or toggle `castShadow`, which triggers shader recompilation).

---

## 5. Exact Style Bible Prompt Blueprint (From Vaibhav Playbook Step 2)
When analyzing 2–4 reference clips via `yt-dlp` + `watch` + `rea-video` + FFmpeg scene detection:
1. Extract contact sheets into `./refs/sheets/`.
2. Write `./STYLE_BIBLE.md` covering:
   - Exact visual beat cadence (avg seconds/angle, cut rhythm, zoom/dolly curves)
   - Signature lighting rig (e.g., cold blue rim, warm key, specular clearcoat, dark backdrop)
   - Cutaway / X-ray / reveal mechanics
   - Subject/object readability proportions for target aspect ratio
   - Audio grammar (narrator pacing, Foley impacts, sub-bed, **hard silence right before climax reveal**)

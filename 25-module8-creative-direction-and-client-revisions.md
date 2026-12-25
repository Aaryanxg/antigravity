# Module 8 — Mind Mapping, Creative Direction & Client Revisions

> **Core truth:** 50% of professional editing happens *outside* the timeline — planning the story before cutting, naming files so nothing breaks at 2 AM, and translating human emotions disguised as vague client notes without losing your sanity or doing unpaid work.

---

## 1. Pre-Production Visual Planning Pipeline (Local, Text-First, Fast)

Before dropping a single clip into Resolve/Premiere/FFmpeg, map the video visually so you catch weak structure *before* wasting hours editing it.

```mermaid
flowchart LR
    A["1. Markmap (Markdown)\nCore premise & branch balance"] --> B["2. Obsidian Canvas\nReference screenshots, B-roll,\nmusic & research cards"]
    B --> C["3. Timed Script (.md)\n[VO] + [Visual] + [[Links]]"]
    C --> D["4. Excalidraw Frames\nRough shot panels & transitions"]
    D --> E["5. NLE / Code Timeline\nAssemble against blueprint"]
```

| Stage | Tool | What You Actually Do | Why It Saves Editing Time |
| :--- | :--- | :--- | :--- |
| **1. Brainstorm** | **Markmap** (Markdown headers `#`, `##`, `###`) | Dump hooks, thesis, chapters, B-roll ideas, CTA | Instantly reveals if one section is bloated or missing a payoff *before* scripting |
| **2. Curation / Beat Board** | **Obsidian Canvas** (infinite board) | Drop screenshots, competitor links, audio refs, PDFs into grouped cards (`Act 1: Hook`, `Visual Refs`, `SFX Ideas`) with arrows | One macro-view corkboard; keeps every asset tied to the project vault |
| **3. Script & Cues** | **Markdown editor** | Pair spoken `[Audio/VO]` lines with `[Visual]` cues and `[[wiki-links]]` back to notes/Canvas | Turns "talking head + hope" into a cuttable A/B-roll plan |
| **4. Storyboard** | **Excalidraw** (`.excalidraw.md` Frames) | Draw fast stick-figure frames, camera moves, UI highlights, transition flowcharts (`Shot 1 → Shot 2`) | Gives a concrete visual blueprint you can export as PNG/SVG placeholders on the timeline |

### Restraint Rule for Planning
- Don't over-design storyboards for a talking-head vlog — a **Markmap bullet outline + 3 rough Excalidraw frames for the hook & climax** is enough.
- Do build full frame-by-frame Excalidraw panels for ads, 3D/motion-graphics sequences, and complex multi-cam or data-viz explainers.

---

## 2. Decoding Vague Client Feedback (Translation Table)

Clients rarely try to be difficult — they feel a reaction in their gut, they just don't own editor vocabulary. Translate the *feeling* into concrete timeline knobs, **then repeat back your diagnosis in plain words before cutting**.

| What Client Says | What They Actually Feel | Likely Technical Fixes | How to Reply (Calm & Specific) |
| :--- | :--- | :--- | :--- |
| **"Make it pop!"** | Visually flat; nothing grabs the eye or stands out | Slight luma/color contrast bump; crisp text/callout animation; snappy whoosh/riser/impact SFX; subtle punch-in on wide shot | *"Got it — feels a bit flat visually right now. I'll lift the contrast, sharpen the key callout graphics, and tighten the transition SFX so key moments stand out."* |
| **"Make it more cinematic."** | Looks like a Zoom call or generic slideshow; low emotion | Slower, motivated cuts; swap generic upbeat track for atmospheric score; richer grade (highlight roll-off, subtle grain, controlled shadows); ambient drones/room tone; *only* add 2.39:1 letterbox if it fits the delivery platform | *"Understood. I'll shift to a moodier grade, replace the upbeat bed with a more atmospheric track, and slow down the pacing around key beats for a bigger-screen feel."* |
| **"It feels slow."** | Attention drifted in a specific stretch | Trim heads/tails & dead air; tighten J/L-cuts; add B-roll sooner over talking head; increase visual variety (angle/punch-in); check if music energy drops | *"Heard — the middle drags a bit. I'll tighten the pauses, bring B-roll in earlier, and raise the visual rhythm through that section."* |
| **"It feels empty / missing something."** | Edit is technically assembled, but sterile and dry | Add subtle room tone, footsteps/ambient layers, UI ticks, motion texture, gentle background blur/depth | *"The cut is clean but a bit dry right now. I'll layer subtle ambient SFX and texture so the space feels lived-in."* |
| **"Give it more energy."** | Low momentum; cuts feel detached from rhythm | Align cuts to music downbeats/transients; escalate pacing toward climax; replace soft dissolves with crisp hard cuts/whips | *"I'll tighten cuts to lock onto the music beats and build momentum with sharper transitions."* |

### How to Prevent Vague Feedback *Before* It Happens
1. **Never send a bare Drive link and ask "What do you think?"** Open-ended emails invite vague memory-based notes.
2. **Use timestamp-based review** (e.g., Frame.io, Vimeo Review, Screenlight) where comments attach to exact timecodes and can even import as NLE markers (XML/EDL).
3. **Ask surgical review questions** when delivering a cut:
   - *"Does the hook in the first 5 seconds earn the watch?"*
   - *"Mark the exact second where your attention starts to drift."*
   - *"Is there any line or visual that feels off-brand?"*
4. **Always ask for 1–2 reference timestamps** when a note is subjective (e.g., *"Can you share a 10-second clip showing the pacing/color vibe you mean?"*).

---

## 3. Version Control, Picture Lock & Naming Hygiene

Never overwrite an export or project timeline. Ever.

### Naming Convention
```text
[ProjectName]_[CutStage]_v[XX]_[YYMMDD].[ext]
```
- **Examples:**
  - `BrandAd_Assembly_v01_261225.mp4`
  - `BrandAd_RoughCut_v02_261226.mp4`
  - `BrandAd_FineCut_v03_261227.mp4`
  - `BrandAd_PICTURELOCK_261228.mp4`
  - `BrandAd_Final_YouTube_16x9_261229.mp4`
- **Zero-padding:** Always use `v01`, `v02`, `v03` (not `v1`, `v10`) so folders sort chronologically.
- **Internal vs External versions:** Use decimals (`v02.1`, `v02.2`) for internal work-in-progress saves; bump whole numbers (`v03`) **only** when delivering a milestone cut to a client.
- **Ban forbidden words:** Never name a file `FINAL.mp4`, `FINAL_v2_REALLYFINAL.mp4`, or `NEW_EDIT.mp4`.

### One Source of Truth Rule
- All feedback lives in **one** review link (not half on WhatsApp, 2 voice notes, 1 email, and a phone call).
- If a client texts feedback, politely summarize it inside the review platform/tracker and ask them to confirm before cutting.

### Picture Lock (The Most Important Gate)
**Picture Lock** = the edit structure, timing, cuts, and pacing are **frozen**. No more trimming or reordering clips.
- Why it matters: Audio mixing, final color grading, VFX, and captions all sync to exact frame numbers. One 12-frame trim *after* Picture Lock triggers a domino effect of broken SFX, shifted grades, and re-timed captions.
- Get explicit written sign-off (`"Approved for Picture Lock — moving to sound mix & final color"`) before starting finishing.

---

## 4. Revision Rounds, Scope Creep & Change Orders

### Contract / Scope Guardrails
1. **Cap included revision rounds** up front (standard: **2 or 3 rounds**).
2. **Define what counts as 1 round:** One *consolidated* batch of feedback from **all** stakeholders — not 5 separate DMs dripped over 4 days.
3. **Distinguish Revision vs Scope Creep:**
   - **Normal revision:** Tweaking pacing, swapping a B-roll clip, adjusting music volume, fixing a typo, slight grade tweak.
   - **Scope creep (out of scope):** Changing the core brief/script after approval, re-editing after Picture Lock, adding a whole new aspect ratio/deliverable, or replacing large sections with newly shot footage.
4. **Use a simple Change Order** (even 3 lines over email) before doing out-of-scope work:
   - What changed (exact task)
   - New delivery date
   - Extra fee / credit cost (or trade-off)
   - Wait for `"Approved"` before opening the timeline.

---

## 5. Self-Check Before Sending Any Cut for Review

- [ ] Correct version number + date in filename (`v02_261226`, never `FINAL`)
- [ ] Technical QC pass done (black frames, flash frames, dead audio, loudness sanity, typos in lower thirds)
- [ ] Upload to single review link with **2–3 specific questions** (not *"Thoughts?"*)
- [ ] Confirm which round this is (`"Here is Rough Cut v02 — Revision Round 1 of 2"`)
- [ ] Remind stakeholders to submit **one consolidated list** by a clear deadline

---

## Sources Verified
- Vague client feedback translation & reframing review questions ([Medium](https://medium.com/), [FileApproved](https://fileapproved.com/), [Frooty AI](https://frooty.ai/), [Note](https://note.com/) — via live web search)
- Post-production version control, Frame.io XML/EDL review workflow, Picture Lock, revision rounds & Change Orders ([Prelap](https://prelap.io/), [Avid](https://avid.com/), [Increditors](https://increditors.com/), [Loopdesk](https://loopdesk.ai/) — via live web search)
- PKM video pre-production pipeline: Markmap → Obsidian Canvas → Markdown script → Excalidraw Frames ([Obsidian](https://obsidian.md/), [Obsidian Stats](https://obsidianstats.com/), [Affine](https://affine.pro/) — via live web search)

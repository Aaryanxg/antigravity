# Full-Transcript Master Secrets (`#02, #03, #04, #16, #18`)

> Captured by reading the **complete end-to-end transcripts** (not summaries) of the 5 richest masterclass videos:
> - `#02` LABS (*Opus 5.6 + Three.js*, 11.2k chars)
> - `#03` Luv Sankhla (*ISRO Film Claude + Blender MasterClass*, 18.0k chars)
> - `#04` Dana Does AI (*Viral Micro Dramas*, 7.6k chars)
> - `#16` Vaibhav Sisinty (*5 Finished Films in Antigravity*, 31.8k chars)
> - `#18` Goretska AI (*ANY Style of Viral 3D Shorts*, 22.4k chars)

---

## 1. Visual & Animation Craft Secrets
- **Zelva's Hand-Drawn 3D Trick (`#16`):** Camera runs at **24 fps** while characters animate at **12 fps** (each pose held for exactly **2 frames**). That single fps mismatch creates the signature hand-crafted look.
- **Pop-Up Book Layering (`#16`):** Separate flat illustrations into foreground / mid / background layers so the camera creates true 2.5D parallax instead of a flat Ken Burns zoom.
- **Real Free Data Beats Fake Graphics (`#16`):** For Vox/map documentaries, pull real coastlines from **Natural Earth** and real archival prints from **Wikimedia Commons** (instead of inventing shapes).
- **Real Free 3D Assets Beat Plastic Primitives (`#18`):** Download free **HDRIs, PBR textures, and rigged human GLBs** for photoreal 3D shorts instead of modeling raw boxes from scratch.
- **Movie Frame as Color Anchor (`#03`):** Always attach 1 real film still (e.g., an *Oppenheimer* frame) for color/contrast mood — otherwise AI defaults to overly bright, flat, plastic lighting.
- **Clean Cut Restraint Discovered by Data (`#16`):**
  - *Zack D. Films* almost never hard-cuts (continuous camera momentum + cool blue rim light + ~¼-second music drop right before the big question!).
  - *Vox* avoids cheap flashy transitions across ~125 clips.
  - Apple-style *launch films* used only **6 hard cuts in 4 full minutes**.

---

## 2. Character & Scene Continuity (Zero Face Drift)
- **Headless / Face-Blurred Full-Body Views (`#02` & `#04` — independently confirmed!):**
  - Character sheet has 3 views: **3/4 front**, **3/4 back**, **close-up face**.
  - **Blur or omit the face** on the full-body views so the AI video model is forced to take identity **100% from the single close-up headshot**.
- **Neutral GRAY Studio Background (`#03` & `#04`):** Never use pure white — white makes AI characters look flat/3D-plastic.
- **Print Character's Name on the Sheet (`#04`):** Reference by name without re-describing clothes/hair every shot.
- **Last-Frame Bridge (`#04`):** Right-click previous generated clip → copy frame (both actor pose AND what sits in front of them) → paste into next 10s segment.
- **3D Previz ≠ Blind Video Input (`#02`):** Don't blindly upload a boxy Three.js animatic MP4 to models that copy pixels literally — translate camera/blocking/timing into structured spec + still references.

---

## 3. Production Economics, Credit Safety & Honesty
- **3-Engine Reality (`#03`):**
  - **Three.js code** = great for rockets, water, clouds, trees, greybox previz (`30s` vs Blender `30m`), **bad for realistic human skin/acting**.
  - **Blender Cycles** = true ray-traced physics & reflections, **slow on laptops** (8h+ for 8s max settings; raw 16h; optimized from **15h → 26m** in `#16`).
  - **AI Video (`Seedance`, `Kling`, etc.)** = great acting/textures, **poor camera control without 3D blocking**.
  - **Winning Combo:** Camera/space from 3D + acting/textures from AI video!
- **Never Run Seedance in 4K (`#03`):** Luv burned **4,700 credits** on one mistake → use **1080p**, and save expensive dialogue models *only* for heavy dialogue/motion shots.
- **Still-First Rule (`#03`):** Approve the **still frame** first (cheap) before converting it into video (expensive).
- **8–15s Demo First (`#18`):** Always validate style, lighting, and hands on a tiny demo before building a full film.
- **AI Can't Write Soulful Scripts (`#03`):** It outputs clichés — a human must supply the emotional hook, truth, and voice.
- **AI Voice Direction (`#02` & `#03`):** Never paste bare dialogue — explicitly mark **emotion, where to breathe, and exact pause duration**.

---

## 4. Multi-Agent & QA Architecture
- **Orchestrator > Coordinator (`#16`):** Don't just spawn 4 helpers and pray they match. Write **ONE shared rules document FIRST** that every helper must follow (camera, materials, sound, tests).
- **Disable Swarm Before Final Polish & Single-GPU Renders (`#16`):** Helpers fighting over one GPU slow Cycles down; disable them after Draft 1 and finish polish/render sequentially.
- **Mandatory Critique Agent (`#18`):** Add a dedicated QA pass checking **clipping objects, broken hand physics, bright glare hiding faces, and inconsistent background characters** before final render.
- **Free-Orbit Check (`#16`):** On 3D browser scenes, verify a real 3D world (not flat fake cards) with a free-orbit camera test.
- **Human Final Watch (`#03`, `#16`, `#17`):** Agents check frames & numbers; **humans check feelings, sound, and live playback**.
- **Reference Bank on GitHub (`#02`):** *"There is no magic prompt; what exists is prepared reference."* Organize style guides & reference classes in a repo so every future project starts sharp.

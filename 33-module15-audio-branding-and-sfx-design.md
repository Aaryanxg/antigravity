# Module 15 — Audio Branding, Foley & Custom SFX Design

> **Core truth:** Viewers forgive slightly imperfect video long before they forgive harsh, flat, or generic stock audio. Custom-layered SFX and a consistent sonic identity turn a timeline edit into something people *recognize with their eyes closed*.

---

## 1. Sonic Logos & Audio Branding

A **sonic logo** (1–4 seconds) triggers emotional memory faster than visuals. Design it using three pillars:

| Pillar | Rule | Real Example |
| :--- | :--- | :--- |
| **Duration** | **1–4 seconds** max (works on ads, intros & UI notifications) | Intel (~3s), Netflix (~2–3s) |
| **Memorability** | Simple rhythm or 2–5 note hook the brain can chunk & hum | Intel: 5-note melodic progression; Netflix: 2-beat rhythmic *Ta-dum* |
| **Timbre (Texture)** | Match brand personality — clean chimes = precision; deep organic percussion = cinema | Netflix: deep cinematic thud (ring tap + wood + anvil); Intel: bright synth chime + marimba |

**Phone-speaker test:** Always audition your sonic logo on a tiny laptop/phone speaker *and* headphones — if it disappears without sub-bass, add mid-range body (`300 Hz–2 kHz`).

---

## 2. The B-P-T Layering Model (Whoosh → Hit → Tail)

Stop dropping one overused stock *"whoosh.mp3"* on every cut. Stack **3 phases across 3 separate frequency bands**:

| Phase | Job | Frequency Band | Example Layers |
| :--- | :--- | :--- | :--- |
| **B — Buildup / Whoosh** | Kinetic motion & rising tension leading *into* the cut | High (`2 kHz–20 kHz`) + swept mid | Air/noise sweep, swishing fabric, resonant LPF opening up toward zero-point |
| **P — Peak / Hit** | Exact frame of impact (**Zero Point**) | Low (`20–150 Hz`, **mono!**) + Mid (`150 Hz–2 kHz`) | Sub drop/sine boom (weight) + pitched-down door slam / metal clang (crunch & phone translation) |
| **T — Tail / Decay** | Space, aftermath, cinematic hang | Mid/High stereo ambience | Dark convolution reverb, time-stretched metallic ring, subtle granular shimmer |

### Two High-Value Transform Tricks
1. **Pitch-down organic sub hits:** Take a real short mid-range sound (heavy door slam, wrench drop) and pitch down `-12` to `-24` semitones — far richer and less synthetic than a bare stock sine wave.
2. **Time-stretch whooshes & tails:** Stretch a crisp whip/metal hit smoothly to create long sweeping risers or cavernous aftermath drones without sounding like canned reverb.
3. **Glue & safety:** Group `Whoosh + Hit + Tail` on one bus → gentle fast-attack compression → brickwall limiter so peaks slam cleanly without clipping.

---

## 3. Foley, Spatial Panning & UCS Library Hygiene

Organize your personal SFX library using the **Universal Category System (UCS)** so you never hunt through `final_whoosh_new2.wav` folders again:

```text
CatID_FXName_CreatorID_SourceID_UserData.wav
```
- **Example:** `FOOTShoe_Sneaker Asphalt Run Loop_AD_MUMBAI_MONO.wav`
- **Common Foley CatIDs:** `FOOT` (footsteps), `COLL` (cloth/jacket rustle), `PROP` (hand props/doors/glasses).
- **Mono source rule:** Record & store core Foley in **mono** — pan it intentionally inside your NLE/DAW so placement matches where the object moves on screen. Reserve stereo/5.1 files for room beds, ambience, and pre-designed spatial sweeps.
- **Voice separation:** Carve a gentle mid-range dip (or sidechain duck) in heavy music/SFX layers so dialogue stays effortless to understand.
- **Commercial-safe free sources** (logged in [09-session5-audit-and-deep-research.md](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/09-session5-audit-and-deep-research.md)): *Sonniss GDC Bundles*, *Freesound (CC0 / CC-BY)*, *Kenney Audio*.

---

## 4. Quick Pre-Mix SFX Checklist

- [ ] Low sub hits (`<150 Hz`) strictly **mono**
- [ ] Impacts align to exact **Zero Point** frame (whoosh peaks *into* it, tail breathes *after*)
- [ ] Repeated UI/footstep cues slightly varied in pitch (`±1–2 semitones`) or volume so they don't sound robotic
- [ ] Personal library entries follow `CatID_FXName_CreatorID_SourceID.wav`
- [ ] Final mix passes [audio_qc_master.py](file:///c:/Users/aditt/Downloads/Antigravity%20universal/docs/creative-training/scripts/audio_qc_master.py) (`-14 LUFS` YT / `-15 LUFS` Reels / `-16 LUFS` stereo podcast)

---

## Sources Verified
- Sonic branding principles, duration, memorability & timbre (Netflix vs Intel) ([MassiveMusic](https://massivemusic.com/), [Sixième Son](https://sixiemeson.com/), [Voice Tag Gods](https://voicetaggods.com/), [Studio Kalex](https://studiokalex.com/), [ElevenLabs](https://elevenlabs.io/) — via live web search)
- B-P-T whoosh-hit-tail layering, frequency allocation, pitch-down & time-stretch tricks ([Aisha Sound](https://aishasound.com/), [Krotos Studio](https://krotos.studio/), [ElevenLabs](https://elevenlabs.io/) — via live web search)
- Universal Category System (UCS) naming, Foley CatIDs & mono/spatial panning workflow ([Audio Tool Kit](https://audio-tool-kit.com/), [Spencer Bruce](https://spencerbruce.com/), [Phil Michalski](https://philmichalski.com/), [Sonofex](https://sonofex.com/) — via live web search)

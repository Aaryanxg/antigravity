# Module 1 — Audio Mixing Intuition & Dialogue Polish

> **Core Truth:** Audiences forgive slightly soft video. They click away in 5 seconds from harsh, muddy, or hollow audio.

---

## 1. High-Pass Filter (HPF): Clean the Floor First
- Roll off below **80–120 Hz** (12–18 dB/oct slope) on almost all dialogue tracks.
- Human speech carries virtually no fundamental info below that range — you only remove AC rumble, mic bumps, traffic hum, and plosive thumps.

---

## 2. Dialogue EQ Problem Map (Train Your Ears, Not Just Eyes)

| Problem Word | Frequency Zone | What It Feels Like | Fix |
| :--- | :---: | :--- | :--- |
| **Muddy / Boomy** | `200–500 Hz` | Speaking under a blanket / muffled chesty lav | Gentle narrow-medium cut `1–3 dB` |
| **Boxy / Nasal** | `500 Hz–1.2 kHz` | Hollow cardboard/bathroom reflection | Sweep narrow bell to find resonance, dip gently |
| **Harsh / Piercing** | `2–5 kHz` | Metallic, tiring upper mids | Dynamic EQ cut only when harsh spikes hit |
| **Sibilance ("S/T/Sh")** | `4–10 kHz` | Sharp hiss hurting ears on phones/headphones | Use a **De-Esser** (not a static high cut) |

---

## 3. Compression & De-Essing (Keep It Invisible)
- **Compression goal:** Control wild jumps (whisper → shout), not squash life out of the voice.
- **Safe starting point:** Ratio **`2:1` to `4:1`**, aiming for **`3–6 dB` gain reduction** on peaks only. Over-compressing lifts ugly room noise and sounds robotic.
- **De-Esser:** Clamps down *only* on the split-second an "S"/"Z"/"Sh" spikes — keeps overall vocal air intact.

---

## 4. Room Tone: The Invisible Sonic Glue
- Digital silence between cut takes creates jarring "black holes" that immediately tell the viewer the edit is chopped.
- Always grab clean **room tone** (location's natural air/AC fingerprint) and lay it continuously under dialogue cuts with tiny **`10–50 ms` crossfades**.

---

## 5. Perspective & Reverb Matching (Especially ADR / Voiceover)
- **Match the shot distance:** Close-ups = dry, intimate; wide shots = slightly less low-end, softer highs, more room reflection.
- **Always use MONO reverb for dialogue** — wide stereo reverb separates the voice from the actor's mouth on screen.
- **Pre-delay** = distance to walls; **Early reflections** = room size; **Decay tail** = surface material (concrete vs carpet).
- **Shared reverb send:** Route dialogue + Foley + ADR for the same scene into *one* shared scene reverb so everyone sounds like they're standing in the exact same room.

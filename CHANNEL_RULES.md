# OmniPulse Daily — Channel & Production Standards

This document records the permanent design, editorial, and engineering rules for **OmniPulse Daily** (`@OmniPulseDaily`). All updates to scripts, templates, or assets must strictly follow these rules.

---

## 1. Editorial & Content Strategy
- **Telugu-First Growth Priority:** Focus on capturing the Telugu-speaking audience through gripping cultural mysteries, ancient engineering secrets, sacred temple phenomena, and viral science breakthroughs before expanding to other Indian languages.
- **Permanent Category Ban:** Legacy static categories (`kids`, `crypto`, `weather`, `books`) are permanently eliminated. Production is focused on 4 daily broadcast verticals:
  1. `trending_devotional`: Sacred temple mysteries, festivals, and divine wonders.
  2. `trending_facts`: Viral nature curiosities, deep ocean, and cosmic phenomena.
  3. `trending_news`: Space, tech breakthroughs, and astronomical events.
  4. `history`: Ancient engineering wonders, untold historical conflicts, and royal legends.
- **3-Act Dramatic Storytelling:**
  - **Act 1 (0–3s):** High-tension mystery cliffhanger. Ban polite school-quiz phrases like *"మీకు తెలుసా?"*.
  - **Act 2 (3–20s):** High-stakes historical conflict or scientific anomaly ("what actually happened in history").
  - **Act 3 (20–28s):** Seamless payoff connecting back to the opening hook.

---

## 2. Visual & Typography Standards
- **Authentic 4K Photographic Media Only:**
  - Harvest topic-matched authentic photographs directly from **Wikimedia Commons Search API** and **Wikipedia REST API**.
  - Zero stock-photo mismatches (e.g. no motherboards for temples, no bedroom furniture for historical sites).
- **Rapid Visual Pacing:**
  - Rapid cuts every **1.8s to 2.0s** with 0.3s smooth `xfade` crossfades (14–17 motion scenes per Short).
  - Multi-directional camera dynamics: alternate between push-in zooms, pull-out reveals, and vertical pans.
  - Saturated cinema color grade: `eq=contrast=1.30:brightness=-0.02:saturation=1.45`.
- **Zero Center Clutter:**
  - Never place static cards, channel logos, or developer pills (`TRENDING_DEVOTIONAL`) in the center of the screen.
- **Kinetic Subtitle Typography:**
  - **Font:** `Nirmala UI` (Windows) / `Noto Sans Telugu` (Linux/CI).
  - **Settings:** `Spacing: 0`, `Fontsize: 64`, `Outline: 6`, `MarginV: 420` (lower-third safe zone).
  - **Dynamic Bounce:** 14% scale pop (`\fscx114\fscy114\t(0,130,\fscx100\fscy100)`) on the active spoken word in vibrant gold (`#FFDD00`).
  - Zero broken vowel ligatures or dotted circles (`దాదాపఁు`).

---

## 3. Audio & Sound Design
- **Cinematic SFX Synchronization:**
  - **Hook Impact:** 45Hz sub-bass boom (`boom.mp3`) hits at second `0.0s`.
  - **Scene Transitions:** High-velocity whoosh swooshes (`whoosh.mp3`) fire at every scene cut.
- **Speech & Ambient BGM Mix:**
  - Speech normalized with dynamic limiting (`alimiter=limit=0.96`, `volume=1.55`).
  - Ambient BGM ducked at `-22dB` with lowpass filtering (`2500Hz`) to preserve vocal clarity on mobile phone speakers.

---

## 4. Competitor-Grade Cover Page (Shorts Thumbnails)
- **100% Authentic Topic Visual:** Primary 4K harvested image filling the full 9:16 frame.
- **Zero Badge Clutter:** No `OMNIPULSE DAILY` pill, no category tag, no `WATCH NOW #SHORTS` button.
- **Explosive 2-Line Hook:** Rendered in giant bold 74pt font (vibrant yellow + crisp white with an 8px solid black drop outline and auto-boundary scaling).

---

## 5. Automation & Deduplication
- **60-Day Anti-Duplication:** Managed via `output/upload_ledger.json` using Jaccard token similarity.
- **4 Daily Broadcast Slots (IST):**
  - `07:45 AM IST` (02:15 UTC): `trending_devotional`
  - `12:50 PM IST` (07:20 UTC): `trending_facts`
  - `05:45 PM IST` (12:15 UTC): `trending_news`
  - `08:50 PM IST` (15:20 UTC): `history`
- Automated runs on GitHub Actions commit the updated ledger back to `origin/main` automatically.

# OmniPulse Daily — Master System Architecture & Production Memory

**Channel:** OmniPulse Daily (`@OmniPulseDaily`)  
**Channel ID:** `UCoELUwhm5-gCqdZLdqH2OPg`  
**Repository:** `showribabu/auto-youtube-pipeline` on branch `main` (`D:\PROJECT\Coding\auto-youtube-pipeline`)  
**Target Audience Priority:** 100% Telugu-first (cultural, devotional, historical, and scientific virality) before expanding to other Indian languages.

---

## 1. Core Production Directives

1. **Permanently Eliminated Legacy Templates:**
   - Static categories (`kids.py` bedtime stories, `crypto.py` price roundups, `weather.py`, `books.py`) are disabled.
   - All production flows through `scripts/content/trends.py` and `scripts/pipeline.py`.

2. **3-Act Retention Storytelling ("What Happened in History"):**
   - **Act 1 (0–3s):** Curiosity hook (`మీకు తెలుసా?...`).
   - **Act 2 (3–20s):** High-stakes historical drama or scientific anomaly ("what actually happened in history" — disputes, engineering attempts, extreme phenomena).
   - **Act 3 (20–28s):** Seamless loop payoff connecting back to the opening question.

3. **Dynamic Authentic 4K Media Engine (`fetch_topic_visuals`):**
   - Direct integration with **Wikimedia Commons Search API** and **Wikipedia REST API**.
   - Strips tracking URL parameters (`?utm_source=...`) to prevent format parsing drops.
   - Filters out SVGs, maps, coins, stamps, flags, and logos.
   - When a topic is Tirumala, Lepakshi, or Kohinoor, 100% of images are genuine, high-resolution photographs of that subject. Zero placeholders.

4. **Cinematic Grading & Visual Motion:**
   - **Resolution:** 1080x1920 (9:16 vertical video).
   - **Transitions:** 2.6s scene pacing with 0.35s smooth crossfades (`xfade=transition=fade`).
   - **Color Grade:** FFmpeg filter `eq=contrast=1.28:brightness=-0.03:saturation=1.4` injected into every Ken Burns zoom/pan pass.
   - **Clean Frame Policy:** Zero static Pillow hook cards blocking the center; zero developer badge pills (`TRENDING_DEVOTIONAL`).

5. **Flawless Telugu Typography (`scripts/subtitles/ass_builder.py`):**
   - **Font:** `Nirmala UI` (Windows) / `Noto Sans Telugu` (Linux/CI).
   - **ASS Style Settings:** `Spacing: 0`, `Fontsize: 58`, `Outline: 6`, `MarginV: 420` (lower-third safe zone).
   - **Shaping:** `Spacing: 0` ensures HarfBuzz renders complex Telugu conjuncts and vowel signs without broken dotted circles (`దాదాపఁు`).
   - **Highlighting:** Spoken word pops in gold (`#FFDD00` / `&H0000DDFF`) with inactive words in white (`#FFFFFF`).

---

## 2. Daily Broadcast Schedule (4 Slots — Telugu First)

| Slot | Time (IST) | Cron (UTC) | Category | Focus |
| :--- | :--- | :--- | :--- | :--- |
| **Morning** | 07:45 AM | `15 2 * * *` | `trending_devotional` | Sacred temple mysteries, festivals & miracles (*Tirumala, Arunachalam, Ramappa*) |
| **Midday** | 12:50 PM | `20 7 * * *` | `trending_facts` | Mind-blowing nature, abyssal ocean & cosmic wonders (*Mariana Trench, Brain Power*) |
| **Afternoon** | 05:45 PM | `15 12 * * *` | `trending_news` | Space breakthroughs, solar storms, tech & ISRO (*Solar Storms, Deep Space*) |
| **Evening** | 08:50 PM | `20 15 * * *` | `history` | Untold Telugu & Indian historical events (*Lepakshi Hanging Pillar, Kohinoor Curse*) |

---

## 3. Verified Live Publications

| Video ID | Title | Published Time | Audit Verification |
| :--- | :--- | :--- | :--- |
| [`VYguc5YW9qI`](https://www.youtube.com/shorts/VYguc5YW9qI) | మీకు తెలుసా? తిరువణ్ణామలై మహా దీపం వెనుక ఉన్న అసలు చరిత్ర? #Shorts | 2026-11-29 05:21 UTC | Full-screen Arunachala & Deepam imagery, clean Telugu typography, cinema color grade. |
| [`pp4TSl0UVHg`](https://www.youtube.com/shorts/pp4TSl0UVHg) | మీకు తెలుసా? తిరుమల ఆనంద నిలయం అంతుచిక్కని రహస్యాలు? #Shorts | 2026-11-29 05:45 UTC | Authentic Golden Ananda Nilayam 4K visuals, lower-third gold pop subtitles, zero screen clutter. |

---

## 4. Key Configuration Files

- Orchestrator: `scripts/pipeline.py`
- Trend & Media Engine: `scripts/content/trends.py`
- Visual Motion & Color Grading: `scripts/visual/motion.py`
- Compositor & Audio Mixer: `scripts/visual/compositor.py`
- Subtitle Engine: `scripts/subtitles/ass_builder.py`
- Deduplication Ledger: `output/upload_ledger.json`
- CI/CD Workflow: `.github/workflows/daily.yml`

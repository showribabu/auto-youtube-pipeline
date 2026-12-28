"""
broll.py - Real 1080x1920 MP4 Video B-Roll Sourcing Engine

Inspired by MoneyPrinterTurbo & ShortGPT.
Fetches high-definition, royalty-free vertical video loops from Pexels / Pixabay / Open Media.
Provides realistic moving video backgrounds (flowing rivers, stormy rain, burning temple diyas,
cosmic galaxy, bustling cities) with fallback to vivid AI cinematography.
"""

import os
import urllib.request
import urllib.parse
import json
from logger import get_logger

logger = get_logger("broll")

# Category to optimized video search query mapping for high visual impact
CATEGORY_VIDEO_QUERIES = {
    "devotional":   "temple incense smoke glowing candle flame spiritual sacred sunrise",
    "weather":      "storm clouds lightning rain falling sunny blue sky clouds moving",
    "facts":        "cosmic stars milky way galaxy ocean deep water microscope cells",
    "motivational": "mountain peak sunrise runner athlete walking towards light clouds",
    "health":       "fresh green salad organic fruits flowing clean mountain stream",
    "tech":         "glowing cyber matrix futuristic digital technology circuit board",
    "crypto":       "digital data stream golden coins finance stock market chart",
    "history":      "ancient stone ruins antique parchment hourglass sand flowing",
    "cooking":      "gourmet food sizzling pan olive oil pouring knife slicing vegetables",
    "kids":         "colorful butterflies flying magical starry fairytale enchanted forest",
    "books":        "vintage library wooden bookshelves turning pages warm golden bokeh",
    "gaming":       "neon cyber lights gamer keyboard glowing particles dark abstract",
    "news":         "world globe rotating modern broadcast studio high tech digital grid",
    "language":     "world travel landmark airplane clouds open notebook writing"
}


def _fetch_wikimedia_video_broll(query: str, out_file: str, slide_idx: int = 0) -> str | None:
    """Fetch a free Creative Commons real video clip (.webm/.mp4) from Wikimedia Commons without an API key."""
    try:
        # Clean to top 1-2 physical keywords so Commons video search returns real motion footage
        words = [w for w in query.split() if len(w) > 3 and w.isalpha()][:2]
        kw = " ".join(words) if words else "river"
        q = urllib.parse.quote(f"filetype:video {kw}")
        url = (
            f"https://commons.wikimedia.org/w/api.php?action=query&generator=search"
            f"&gsrnamespace=6&gsrsearch={q}&gsrlimit=6&prop=imageinfo&iiprop=url|mime|size&format=json"
        )
        req = urllib.request.Request(url, headers={"User-Agent": "OmniPulsePipeline/2.0 (admin@omnipulse.org)"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
        pages = list(data.get("query", {}).get("pages", {}).values())
        video_urls = []
        for p in pages:
            ii = (p.get("imageinfo") or [{}])[0]
            mime = ii.get("mime", "")
            u = ii.get("url", "")
            sz = ii.get("size", 0)
            # Reject massive >25MB raw videos to keep CI fast
            if ("video/" in mime) and u and 100_000 < sz < 25_000_000:
                video_urls.append(u)
        if not video_urls:
            return None
        target_u = video_urls[slide_idx % len(video_urls)]
        req_dl = urllib.request.Request(target_u, headers={"User-Agent": "OmniPulsePipeline/2.0 (admin@omnipulse.org)"})
        with urllib.request.urlopen(req_dl, timeout=18) as r_dl, open(out_file, "wb") as f:
            f.write(r_dl.read())
        if os.path.exists(out_file) and os.path.getsize(out_file) > 80_000:
            logger.info(f"✓ Wikimedia real motion video downloaded -> {out_file}")
            return out_file
    except Exception as e:
        logger.debug(f"Wikimedia video fetch skipped ({query}): {e}")
    return None


def fetch_vertical_video_broll(category: str, cache_dir: str, slide_idx: int = 0, topic_query: str = "") -> str | None:
    """
    Search and download a free real video clip for the given category/topic.
    1. Pexels Video API (if PEXELS_API_KEY is set).
    2. Free Zero-API Wikimedia Commons video clips (rivers, trains, water wheels, nature).
    Returns path to downloaded video file, or None if unavailable.
    """
    pexels_key = os.environ.get("PEXELS_API_KEY")
    query = topic_query or CATEGORY_VIDEO_QUERIES.get(category.lower(), "cinematic nature dramatic landscape")
    os.makedirs(cache_dir, exist_ok=True)
    out_file = os.path.join(cache_dir, f"broll_{category}_{slide_idx}.mp4")

    # If already cached and valid, reuse
    if os.path.exists(out_file) and os.path.getsize(out_file) > 100_000:
        return out_file

    # 1. Pexels Video API (Portrait 9:16)
    if pexels_key:
        try:
            encoded_q = urllib.parse.quote(query)
            url = f"https://api.pexels.com/videos/search?query={encoded_q}&orientation=portrait&per_page=3"
            req = urllib.request.Request(url, headers={"Authorization": pexels_key, "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode())
                videos = data.get("videos", [])
                if videos:
                    target_vid = videos[slide_idx % len(videos)]
                    video_files = target_vid.get("video_files", [])
                    hd_file = next((f for f in video_files if f.get("quality") == "hd" and f.get("height", 0) >= 1280), None)
                    if not hd_file and video_files:
                        hd_file = video_files[0]
                    if hd_file and hd_file.get("link"):
                        dl_url = hd_file["link"]
                        logger.info(f"Downloading Pexels vertical video: {dl_url[:60]}...")
                        urllib.request.urlretrieve(dl_url, out_file)
                        if os.path.exists(out_file) and os.path.getsize(out_file) > 50_000:
                            logger.info(f"✓ Pexels B-roll downloaded successfully: {out_file}")
                            return out_file
        except Exception as e:
            logger.debug(f"Pexels fetch failed: {e}")

    # 2. Zero-API Wikimedia Commons real video fallback
    wiki_vid = os.path.join(cache_dir, f"wiki_broll_{slide_idx}.webm")
    if os.path.exists(wiki_vid) and os.path.getsize(wiki_vid) > 80_000:
        return wiki_vid
    return _fetch_wikimedia_video_broll(query, wiki_vid, slide_idx=slide_idx)

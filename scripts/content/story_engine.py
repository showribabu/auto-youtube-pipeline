"""
story_engine.py - Hybrid AI + Zero-API Character Story & 2.5D Storyboard Generator

Combines:
1. Live Google Gemini API (when GEMINI_API_KEY is configured and within quota) to
   author brand-new Telugu AI-human, Flashman-superhero, mystery, and history
   scripts + synchronized 2.5D Canvas scene blueprints every day.
2. Automatic seamless fallback to character_stories.py (zero-API curated +
   procedural character story vault) whenever no API key is present or credits
   are exhausted — guaranteeing 0% pipeline downtime.
"""

import json
import os
import re
import urllib.error
import urllib.request

from logger import get_logger

logger = get_logger("story_engine")

VALID_BACKDROPS = {
    "storm_city", "neon_lab", "ancient_fort", "golden_temple", "deep_space",
    "courtroom", "forest_night", "sunset_horizon", "clockwork_void", "ocean_abyss",
}
VALID_CHARACTERS = {
    "flashman", "hero_human", "scientist", "warrior_queen", "sage",
    "detective", "astronaut", "ai_entity",
}
VALID_POSES = {
    "running", "hero_landing", "thinking", "shocked", "pointing",
    "explaining", "triumph", "dodging", "floating",
}
VALID_EXPRESSIONS = {"focused", "shocked", "determined", "happy", "worried", "awe"}
VALID_PROPS = {
    "", "lightning_orb", "hologram_screen", "ancient_scroll", "galaxy_spiral",
    "shield", "clock_gears", "microchip", "temple_diya", "train", "hourglass",
}
VALID_CAMERAS = {
    "z_zoom_in", "whip_pan_left", "whip_pan_right", "tilt_reveal",
    "orbit_drift", "impact_shake",
}
VALID_TRANSITIONS = {"zoom_through", "whip", "page_flip", "iris_wipe", "flash_cut"}
VALID_SFX = {"whoosh", "boom", "zap", "chime"}

SLOT_THEME_HINTS = {
    "trending_devotional": (
        "Create an intense Telugu spiritual/mythological character story "
        "(e.g. Krishna, Shiva, Narada, Hanuman, Bhakta moral mystery or temple legend). "
        "Default character='sage' or 'warrior_queen', backdrop='golden_temple' or 'sunset_horizon'."
    ),
    "trending_facts": (
        "Create a thrilling Telugu story starring an expressive superhero character like "
        "'Flashman' (మెరుపు వీరుడు ఫ్లాష్‌మ్యాన్) OR a curious science/ocean/time-travel human character "
        "solving a real-world physics/brain/nature danger! "
        "Default character='flashman' or 'scientist' or 'astronaut'."
    ),
    "trending_news": (
        "Create a gripping Telugu AI-Human Drama / Future Tech Thriller / Space Survival story "
        "(human vs AI dilemma, deepfake trap, Mars/space survival, futuristic invention twist). "
        "Default character='ai_entity', 'hero_human', or 'astronaut', backdrop='neon_lab' or 'deep_space'."
    ),
    "history": (
        "Create an epic Telugu historical strategy/mystery drama "
        "(Tenali Rama wit, Rani Rudramadevi war strategy, Chanakya, Vikramaditya, Vijayanagara marvel). "
        "Default character='warrior_queen', 'sage', or 'detective', backdrop='ancient_fort' or 'courtroom'."
    ),
}


def _sanitize_scene(raw_scene: dict, default_char: str = "hero_human", default_bg: str = "neon_lab") -> dict:
    backdrop = str(raw_scene.get("backdrop", default_bg)).strip().lower()
    if backdrop not in VALID_BACKDROPS:
        backdrop = default_bg

    character = str(raw_scene.get("character", default_char)).strip().lower()
    if character not in VALID_CHARACTERS:
        character = default_char

    pose = str(raw_scene.get("pose", "explaining")).strip().lower()
    if pose not in VALID_POSES:
        pose = "explaining"

    expr = str(raw_scene.get("expression", "determined")).strip().lower()
    if expr not in VALID_EXPRESSIONS:
        expr = "determined"

    prop = str(raw_scene.get("prop", "")).strip().lower()
    if prop not in VALID_PROPS:
        prop = ""

    camera = str(raw_scene.get("camera", "orbit_drift")).strip().lower()
    if camera not in VALID_CAMERAS:
        camera = "orbit_drift"

    trans = str(raw_scene.get("transition", "whip")).strip().lower()
    if trans not in VALID_TRANSITIONS:
        trans = "whip"

    sfx = str(raw_scene.get("sfx", "whoosh")).strip().lower()
    if sfx not in VALID_SFX:
        sfx = "whoosh"

    accent = str(raw_scene.get("accent", "#FFD43B")).strip()
    if not re.match(r"^#[0-9a-fA-F]{6}$", accent):
        accent = "#FFD43B"

    label = str(raw_scene.get("label", "")).strip()[:18]
    return {
        "backdrop": backdrop,
        "character": character,
        "pose": pose,
        "expression": expr,
        "prop": prop,
        "camera": camera,
        "transition": trans,
        "accent": accent,
        "sfx": sfx,
        "label": label,
    }


def _generate_with_gemini(category: str, lang: str, recent_titles: set[str]) -> dict | None:
    """Call Gemini REST API (if GEMINI_API_KEY is set) to author a fresh character story JSON."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    from content.dedup import clean_title, is_topic_duplicate

    norm = category.lower()
    if "devotional" in norm:
        target = "trending_devotional"
    elif "history" in norm:
        target = "history"
    elif "news" in norm or "tech" in norm:
        target = "trending_news"
    else:
        target = "trending_facts"

    theme_hint = SLOT_THEME_HINTS.get(target, SLOT_THEME_HINTS["trending_facts"])
    avoid_list = sorted(recent_titles)[:25]

    prompt = f"""You are an elite Telugu YouTube Shorts Storyteller and 2.5D Motion-Graphics Storyboard Director.
Task: {theme_hint}

Strict Rules:
1. Language: Natural conversational spoken Telugu (`te`) — unless lang='{lang}' is 'en' or 'hi'.
2. ZERO cliché openers like "మీకు తెలుసా?" or "Did you know?". Start immediately with a high-stakes visual hook or action!
3. Title must be <= 80 characters, punchy, NO hashtags inside title, and MUST NOT overlap these recently published topics: {avoid_list}.
4. `hook` is 1 dramatic opening sentence (8-12 words). `lines` has 5 to 6 vivid narrative escalation beats ending with a twist or thought-provoking loop.
5. `scenes` has 7 storyboard scenes matching the narration flow, choosing ONLY from these exact enums:
   - backdrop: {sorted(VALID_BACKDROPS)}
   - character: {sorted(VALID_CHARACTERS)}
   - pose: {sorted(VALID_POSES)}
   - expression: {sorted(VALID_EXPRESSIONS)}
   - prop: {sorted(p for p in VALID_PROPS if p)}
   - camera: {sorted(VALID_CAMERAS)}
   - transition: {sorted(VALID_TRANSITIONS)}
   - sfx: {sorted(VALID_SFX)}
   - accent: hex color like "#FFD43B"
   - label: optional crisp 1-2 word visual badge (max 15 chars, ASCII or short Telugu, or "")
6. `subtitle_mode`: choose `"kinetic_safe"` for fast science/dialogue facts or `"hook_only"` for pure cinematic action storytelling.
7. `bgm_mood`: `"heroic_tension"`, `"mystery_pulse"`, `"devotional_warm"`, or `"none"`.

Return ONLY valid JSON matching this schema:
{{
  "title": "...",
  "hook": "...",
  "lines": ["...", "...", "...", "...", "..."],
  "description": "...",
  "tags": ["...", "..."],
  "visual_style": "flashman_hero",
  "subtitle_mode": "kinetic_safe",
  "bgm_mood": "heroic_tension",
  "scenes": [
    {{"backdrop": "...", "character": "...", "pose": "...", "expression": "...", "prop": "...", "camera": "...", "transition": "...", "accent": "#FFD43B", "sfx": "whoosh", "label": ""}}
  ]
}}"""

    models = [
        os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash",
        "gemini-2.0-flash",
    ]
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.9,
            "responseMimeType": "application/json",
        },
    }

    for model_name in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            raw_text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
            )
            if not raw_text:
                continue
            parsed = json.loads(raw_text)
            title = clean_title(str(parsed.get("title", ""))[:84])
            hook = str(parsed.get("hook", "")).strip()
            lines = [str(ln).strip() for ln in parsed.get("lines", []) if str(ln).strip()]
            raw_scenes = parsed.get("scenes", [])

            if not title or len(lines) < 4 or len(raw_scenes) < 4:
                logger.warning(f"Gemini ({model_name}) returned incomplete story fields; trying fallback.")
                continue
            if is_topic_duplicate(title, recent_titles):
                logger.warning(f"Gemini ({model_name}) repeated a recent topic '{title}'; falling back.")
                continue
            if lang == "te" and not any(0x0C00 <= ord(c) <= 0x0C7F for c in title):
                logger.warning(f"Gemini ({model_name}) title missing Telugu script; falling back.")
                continue

            scenes = [_sanitize_scene(sc) for sc in raw_scenes[:10]]
            spoken_lines = [hook] + lines if (hook and hook[:16] not in lines[0]) else lines
            sub_mode = parsed.get("subtitle_mode", "kinetic_safe")
            if sub_mode not in ("kinetic_safe", "hook_only"):
                sub_mode = "kinetic_safe"
            bgm_mood = parsed.get("bgm_mood", "heroic_tension")
            if bgm_mood not in ("heroic_tension", "mystery_pulse", "devotional_warm", "none"):
                bgm_mood = "heroic_tension"

            logger.info(f"✓ Gemini ({model_name}) authored fresh story: {title}")
            return {
                "id": f"gemini_{model_name}",
                "category": target,
                "title": title,
                "hook": hook,
                "script_lines": lines,
                "full_script": " ".join(spoken_lines),
                "tags": [str(t) for t in parsed.get("tags", [])[:8]],
                "description": str(parsed.get("description", title)),
                "rate": "+8%",
                "visual_mode": "canvas_25d",
                "visual_style": str(parsed.get("visual_style", "ai_human_drama")),
                "subtitle_mode": sub_mode,
                "bgm_mood": bgm_mood,
                "scenes": scenes,
                "visual_urls": [],
                "source": f"gemini:{model_name}",
            }
        except urllib.error.HTTPError as he:
            body = ""
            try:
                body = he.read().decode("utf-8", errors="ignore")[:180]
            except Exception:
                pass
            logger.warning(f"Gemini API HTTP {he.code} on {model_name} (quota/credits/auth?): {body}")
            if he.code in (400, 401, 403):
                break
        except Exception as e:
            logger.warning(f"Gemini API failed on {model_name}: {e}")

    return None


def generate_dynamic_story(category: str, lang: str = "te", recent_titles: set[str] | None = None) -> dict | None:
    """
    Generate an original high-craft Short:
    1. Live Gemini API if GEMINI_API_KEY is available and within quota.
    2. Smart slot routing:
       - 'trending_devotional' & 'history' -> Real-Photo Archival Documentary HUD first (temples, forts, heritage)
       - 'trending_facts' & 'trending_news' -> Alternates between HTML5 Canvas Flashman/AI-Human Stories and Real-Photo Engineering Documentaries
    3. Seamless cross-fallback so scheduled broadcasts never stall.
    """
    recent_titles = recent_titles or set()

    story = _generate_with_gemini(category, lang, recent_titles)
    if story:
        return story

    norm = category.lower()
    is_character_slot = ("facts" in norm or "news" in norm or "tech" in norm)
    # Alternate character/AI-human Canvas stories cleanly across facts & news runs
    prefer_canvas = is_character_slot and ((len(recent_titles) + (0 if "facts" in norm else 1)) % 2 == 1)

    from content.documentary_vault import get_documentary_story
    from content.character_stories import get_character_story

    if prefer_canvas:
        char_story = get_character_story(category, lang=lang, recent_titles=recent_titles)
        if char_story:
            char_story.setdefault("source", "offline_character_vault")
            logger.info(f"✓ HTML5 Canvas Character Story selected ({char_story['id']}): {char_story['title']}")
            return char_story

    doc_story = get_documentary_story(category, lang=lang, recent_titles=recent_titles)
    if doc_story:
        logger.info(f"✓ Real-Photo Documentary Story selected ({doc_story['id']}): {doc_story['title']}")
        return doc_story

    fallback_story = get_character_story(category, lang=lang, recent_titles=recent_titles)
    if fallback_story:
        fallback_story.setdefault("source", "offline_character_vault")
        logger.info(f"✓ HTML5 Canvas Character Story selected ({fallback_story['id']}): {fallback_story['title']}")
    return fallback_story

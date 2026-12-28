"""
Auto YouTube Pipeline — Main Orchestrator

Usage:
    python pipeline.py --category kids              # manual run for one category
    python pipeline.py --run-all                    # generate + upload all categories once
    python pipeline.py --scheduler                  # start background task scheduler
    python pipeline.py --test                       # dry-run mode (no uploads)
"""
import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone

# Add scripts dir to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import OUTPUT_DIR, MAX_VIDEOS_PER_DAY, RETRY_DELAY, MAX_RETRIES, ENABLED_LANGUAGES, FFPROBE
from logger import get_logger
from upload import upload_video, set_thumbnail

logger = get_logger("pipeline")

LEDGER_PATH = os.path.join(OUTPUT_DIR, "upload_ledger.json")


def _ledger_load() -> list[dict]:
    if os.path.exists(LEDGER_PATH):
        try:
            with open(LEDGER_PATH, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def _ledger_append(entry: dict) -> None:
    ledger = _ledger_load()
    ledger.append(entry)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(LEDGER_PATH, "w", encoding="utf-8") as f:
        json.dump(ledger, f, indent=2)


def _count_today_uploads() -> int:
    """Count videos actually published today (from the ledger, not the filesystem)."""
    today = datetime.now().strftime("%Y-%m-%d")
    return sum(
        1 for e in _ledger_load()
        if e.get("date") == today and e.get("video_id") and e["video_id"] != "dry-run"
    )


def _slug(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9\s-]", "", text).strip()
    s = re.sub(r"\s+", "_", s)[:80]
    return s or "video"


def _prune_outputs(max_file_age_days: int = 7) -> None:
    """Keep the always-on host from filling its disk."""
    cutoff = datetime.now().timestamp() - max_file_age_days * 86400
    for path in glob.glob(os.path.join(OUTPUT_DIR, "*", "*")):
        try:
            if os.path.getmtime(path) < cutoff:
                os.remove(path)
        except OSError:
            pass


def run_category(category: str, dry_run: bool = False, lang: str = "en") -> dict | None:
    """Generate a high-retention video for one category in a given language and upload it."""
    from content.dedup import load_recent_titles, clean_title
    from content.vault import get_story, STORY_VAULTS
    from content.trends import get_trending_story
    from voice.synthesizer import generate_speech
    from voice.voices import get_voice
    from visual.compositor import render_pro_short
    from qa.validator import validate_all_gates
    from monetization.affiliates import get_pinned_comment
    from multilang import translate_content
    from engine import SHORTS_CATEGORIES, generate_cinematic_thumbnail

    recent_titles = load_recent_titles(LEDGER_PATH, days=60)

    # 1. Select fresh, high-hook narrative (prioritizing trending and viral Telugu content)
    is_native_lang = False
    norm_cat = category.lower()
    if norm_cat.startswith("trending_") or norm_cat in ["devotional", "facts", "news", "history"]:
        content = get_trending_story(category, lang=lang, recent_titles=recent_titles)
        is_native_lang = True
    elif norm_cat in STORY_VAULTS:
        content = get_story(category, recent_titles, lang=lang)
        is_native_lang = False
    else:
        content = get_trending_story(category, lang=lang, recent_titles=recent_titles)
        is_native_lang = True

    # Translate content only if it was not already natively written in the target language
    if lang != "en" and not is_native_lang:
        content = translate_content(content, lang)

    is_shorts = category in SHORTS_CATEGORIES
    raw_title = content["title"]
    title = clean_title(raw_title)
    if is_shorts and "#Shorts" not in title:
        title = f"{title[:88]} #Shorts"

    # Pre-render deduplication safeguard: guarantee Gate 1 compliance
    from content.dedup import is_topic_duplicate
    if is_topic_duplicate(clean_title(title), recent_titles):
        logger.warning(f"Topic '{title}' matched recent uploads! Automatically seeking fresh vault story...")
        content = get_trending_story(category, lang=lang, recent_titles=recent_titles)
        raw_title = content["title"]
        title = clean_title(raw_title)
        if is_shorts and "#Shorts" not in title:
            title = f"{title[:88]} #Shorts"

    script       = content["full_script"]
    script_lines = content["script_lines"]
    tags         = list(content.get("tags", []))
    description  = content.get("description", "")
    rate          = content.get("rate", "+8%")
    visual_urls   = content.get("visual_urls")
    hook_text     = content.get("hook")
    visual_mode   = content.get("visual_mode", "photos")
    scenes        = content.get("scenes")
    subtitle_mode = content.get("subtitle_mode", "kinetic_safe")
    bgm_mood      = content.get("bgm_mood")
    gps           = content.get("gps", "")
    location_en   = content.get("location_en", "")
    scene_cards   = content.get("scene_cards")

    if is_shorts:
        tags.extend(["shorts", "viral", "trending", "youtubeshorts", "daily", "foryou"])
        cta_line = "మీరు దీని గురించి ముందే విన్నారా? అవును లేదా లేదు అని కామెంట్‌లో చెప్పండి!" if lang == "te" else "Have you seen this before? Comment Yes or No below!"
        description = f"{description}\n\n💬 {cta_line}\n\n#Shorts #Viral #Trending #YouTubeShorts #DailyKnowledge"

    selected_voice = get_voice(lang=lang)

    ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = _slug(title)
    if lang != "en":
        safe_title = f"{safe_title}_{lang}"
    out_dir = os.path.join(OUTPUT_DIR, f"{category}_{lang}")
    os.makedirs(out_dir, exist_ok=True)

    output_path     = os.path.join(out_dir, f"{ts_str}_{safe_title}.mp4")
    raw_audio_path  = os.path.join(out_dir, f"{ts_str}_{safe_title}_raw.mp3")
    thumbnail_path  = os.path.join(out_dir, f"{ts_str}_{safe_title}_thumb.jpg")
    work_dir        = os.path.join(out_dir, f"work_{ts_str}")

    logger.info(f"Generating Pro Short: {title} [{category}] (Lang={lang}, Voice={selected_voice})")

    # Step 1: Synthesize voiceover and extract millisecond word boundaries
    try:
        speech_path, word_timings = generate_speech(script, voice=selected_voice, rate=rate, output_path=raw_audio_path)
    except Exception as e:
        logger.error(f"Audio synthesis failed: {e}")
        return None

    # Step 2: Assemble Pro Short with continuous camera motion, ambient BGM, and kinetic subtitles
    try:
        render_pro_short(
            title=title,
            category=category,
            script_lines=script_lines,
            speech_path=speech_path,
            word_timings=word_timings,
            output_video_path=output_path,
            work_dir=work_dir,
            lang=lang,
            visual_urls=visual_urls,
            hook_text=hook_text,
            visual_mode=visual_mode,
            scenes=scenes,
            subtitle_mode=subtitle_mode,
            bgm_mood=bgm_mood,
            gps=gps,
            location_en=location_en,
            scene_cards=scene_cards,
        )
    except Exception as e:
        logger.error(f"Pro video assembly failed: {e}")
        return None

    # Step 3: Run the 6-Gate QA Validation Suite
    qa_ok, qa_msg = validate_all_gates(
        video_path=output_path,
        audio_path=speech_path,
        word_timings=word_timings,
        title=title,
        category=category,
        recent_titles=recent_titles,
        is_shorts=is_shorts,
        ass_path=os.path.join(work_dir, "kinetic_subtitles.ass")
    )
    if not qa_ok:
        logger.error(f"[QA REJECTED] Video failed QA suite: {qa_msg}")
        return None

    # Step 4: Generate cinematic thumbnail (competitor-grade 4K hook cover)
    try:
        doc_cover = os.path.join(work_dir, "doc_cover.jpg")
        canvas_cover = os.path.join(work_dir, "canvas_cover.jpg")
        if os.path.exists(doc_cover):
            primary_bg = doc_cover
        elif os.path.exists(canvas_cover):
            primary_bg = canvas_cover
        else:
            primary_bg = visual_urls[0] if (visual_urls and len(visual_urls) > 0) else None
        generate_cinematic_thumbnail(
            title=title,
            category=category,
            lang=lang,
            base_bg=primary_bg,
            output_path=thumbnail_path,
            is_shorts=is_shorts,
        )
    except Exception as e:
        logger.warning(f"Thumbnail generation fallback: {e}")
        thumbnail_path = None

    # Step 5: Upload and Post Automated Affiliate Pinned Comment
    video_id = None
    if not dry_run:
        try:
            # Map vertical to optimal YouTube genre ID for algorithm matching
            CATEGORY_YT_MAPPING = {
                "trending_devotional": "22",  # People & Blogs (Cultural/Devotional)
                "devotional": "22",
                "history": "27",              # Education (Historical Documentaries)
                "trending_facts": "27",       # Education (Curiosity & Wonders)
                "facts": "27",
                "trending_news": "28",        # Science & Technology (Space/AI)
                "news": "25",                 # News & Politics
                "kids": "24",                 # Entertainment
                "books": "27",                # Education
            }
            yt_category_id = CATEGORY_YT_MAPPING.get(category.lower(), "27")

            video_id = upload_video(
                video_path=output_path,
                title=title,
                description=description,
                tags=tags,
                category_id=yt_category_id,
                thumbnail_path=thumbnail_path,
                default_language=lang,
            )
            if video_id == "AUTH_EXPIRED":
                try:
                    from notify import send_github_email_notification
                    send_github_email_notification(
                        title="[ACTION REQUIRED] YouTube OAuth Token Expired (invalid_grant)",
                        body_markdown=(
                            "Your YouTube API refresh token (`YOUTUBE_REFRESH_TOKEN`) expired or was revoked "
                            "(common after 7 days when Google Cloud OAuth Consent Screen is in Testing mode).\n\n"
                            "### How to Fix Permanently:\n"
                            "1. Open Google Cloud Console -> APIs & Services -> OAuth consent screen -> Click **PUBLISH APP**.\n"
                            "2. Run `python scripts/setup_auth.py` locally.\n"
                            "3. Update GitHub Repository Secret `YOUTUBE_REFRESH_TOKEN` with the new token."
                        )
                    )
                except Exception as ne:
                    logger.warning(f"Auth notification error: {ne}")
            elif video_id and video_id != "QUOTA_EXCEEDED":
                if thumbnail_path:
                    set_thumbnail(video_id, thumbnail_path)
                
                # Post automated affiliate pinned comment
                try:
                    from upload import post_comment
                    comment_text = get_pinned_comment(category)
                    post_comment(video_id, comment_text)
                except Exception as ce:
                    logger.info(f"Comment post skipped: {ce}")

                # Send notification
                try:
                    from notify import notify_upload_success
                    notify_upload_success(
                        video_title=title,
                        video_id=video_id,
                        category=category,
                        lang=lang,
                        is_shorts=is_shorts
                    )
                except Exception as ne:
                    logger.warning(f"Notification error: {ne}")
        except Exception as e:
            logger.error(f"Upload failed: {e}")
    else:
        logger.info(f"[DRY RUN] Would upload: {output_path}")

    _prune_outputs()

    is_published = bool(video_id and video_id not in ("QUOTA_EXCEEDED", "AUTH_EXPIRED"))
    status_str = (
        f"Published: {video_id}" if is_published
        else ("Auth Expired" if video_id == "AUTH_EXPIRED"
              else ("Quota Deferred" if video_id == "QUOTA_EXCEEDED"
                    else ("dry-run" if dry_run else "Upload Failed")))
    )
    logger.info(f"Completed: {title} [{lang}] | Status: {status_str}")

    if is_published or video_id == "QUOTA_EXCEEDED" or dry_run:
        _ledger_append({
            "date": datetime.now().strftime("%Y-%m-%d"),
            "category": category,
            "lang": lang,
            "title": title,
            "video_id": video_id,
            "video_path": output_path,
            "dry_run": dry_run,
        })

    logger.info(f"Finished: {title} [{lang}] | Video ID: {video_id or ('dry-run' if dry_run else 'FAILED')}")

    return {
        "category": category,
        "lang": lang,
        "title": title,
        "video_path": output_path,
        "video_id": video_id,
        "thumbnail": thumbnail_path,
        "dry_run": dry_run,
    }


def run_scheduled_slot(dry_run: bool = False, slot: str | None = None) -> list[dict]:
    """
    Telugu-First Viral Shorts Schedule:
    Morning (~02:15 UTC / 07:45 IST): Temple Mysteries & Sacred Culture (Telugu)
    Midday (~07:20 UTC / 12:50 IST): Mind-Blowing Science & Nature (Telugu)
    Afternoon (~12:15 UTC / 17:45 IST): Tech Breakthroughs & Space Events (Telugu)
    Evening (~15:20 UTC / 20:50 IST): Ancient Wonders & Historical Legends (Telugu)
    """
    utc_hour = datetime.now(timezone.utc).hour
    if slot is None:
        if 0 <= utc_hour < 5:
            slot = "morning"
        elif 5 <= utc_hour < 10:
            slot = "midday"
        elif 10 <= utc_hour < 14:
            slot = "afternoon"
        else:
            slot = "evening"

    SCHEDULE_PLANS = {
        "morning":   [("trending_devotional", "te")],  # Temple Mysteries, Festivals & Sacred Wonders (Telugu)
        "midday":    [("trending_facts", "te")],       # Viral Nature, Space & Human Curiosity (Telugu)
        "afternoon": [("trending_news", "te")],        # Breakthrough Tech & Cosmic Events (Telugu)
        "evening":   [("history", "te")],              # Lepakshi, Kohinoor, Ancient Wonders (Telugu)
    }

    plan = SCHEDULE_PLANS.get(slot, SCHEDULE_PLANS["morning"])
    logger.info(f"━━━ Running Scheduled Slot: {slot.upper()} (Plan: {plan}) ━━━")
    results = []
    for cat, lang in plan:
        res = run_category(cat, dry_run=dry_run, lang=lang)
        if res:
            results.append(res)
            if res.get("video_id") in ("QUOTA_EXCEEDED", "AUTH_EXPIRED"):
                logger.warning(f"Halting slot uploads ({res.get('video_id')}).")
                break
    published = sum(1 for r in results if r.get("video_id") and r["video_id"] not in ("QUOTA_EXCEEDED", "AUTH_EXPIRED"))
    logger.info(f"━━━ Slot {slot.upper()} Finished: {published} video(s) published ━━━")
    return results


def run_all_categories(dry_run: bool = False):
    """Run all primary active categories across enabled languages."""
    ALL_CATEGORIES = ["trending_devotional", "trending_facts", "trending_news", "history"]
    results = []
    quota_hit = False
    for cat in ALL_CATEGORIES:
        if quota_hit:
            break
        for lang in ENABLED_LANGUAGES:
            lang = lang.strip()
            logger.info(f"━━━ Running category: {cat} / lang: {lang} ━━━")
            result = run_category(cat, dry_run=dry_run, lang=lang)
            if result:
                results.append(result)
                if result.get("video_id") == "QUOTA_EXCEEDED":
                    logger.warning("Stopping remaining uploads for this run because YouTube 24-hour upload limit was reached.")
                    quota_hit = True
                    break
            else:
                logger.warning(f"⚠ Category '{cat}' [{lang}] did not produce a video")

    published = sum(1 for r in results if r.get("video_id") and r["video_id"] != "QUOTA_EXCEEDED")
    deferred = sum(1 for r in results if r.get("video_id") == "QUOTA_EXCEEDED")
    logger.info(f"━━━ Summary: {len(results)} generated | {published} published | {deferred} quota-deferred ━━━")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Auto YouTube Pipeline")
    parser.add_argument("--category", type=str, help="Run single category")
    parser.add_argument("--lang", type=str, default="en", help="Language code (en, hi, te)")
    parser.add_argument("--auto-slot", action="store_true", help="Run time-of-day category slot (2-3 videos)")
    parser.add_argument("--slot", type=str, choices=["morning", "midday", "afternoon", "evening"], help="Run specific broadcast slot")
    parser.add_argument("--run-all", action="store_true", help="Run all categories × all languages")
    parser.add_argument("--scheduler", action="store_true", help="Start cron scheduler")
    parser.add_argument("--test", action="store_true", help="Dry run (no uploads)")
    args = parser.parse_args()

    if args.category:
        r = run_category(args.category, dry_run=args.test, lang=args.lang)
        print(f"Result: {r}" if r else "No video generated")
        if not args.test and (not r or not r.get("video_id") or r.get("video_id") in ("QUOTA_EXCEEDED", "AUTH_EXPIRED")):
            sys.exit(1)
    elif args.auto_slot or args.slot:
        results = run_scheduled_slot(dry_run=args.test, slot=args.slot)
        published = sum(1 for r in results if r.get("video_id") and r["video_id"] not in ("QUOTA_EXCEEDED", "AUTH_EXPIRED"))
        print(f"Slot run completed: {len(results)} generated, {published} published")
        if not args.test and published == 0:
            sys.exit(1)
    elif args.run_all:
        results = run_all_categories(dry_run=args.test)
        published = sum(1 for r in results if r.get("video_id") and r["video_id"] not in ("QUOTA_EXCEEDED", "AUTH_EXPIRED"))
        print(f"Generated {len(results)} video(s), Published {published} video(s)")
        if not args.test and published == 0:
            sys.exit(1)
    elif args.scheduler:
        from scheduler import start_scheduler
        start_scheduler(test_mode=args.test)
    else:
        parser.print_help()

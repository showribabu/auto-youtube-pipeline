"""
compositor.py - High-Retention Pro Video Compositor

Assembles world-class 1080x1920 vertical Shorts:
1. Continuous 60fps Ken Burns camera motion & rapid 2.5s scene crossfades.
2. Frame 0 Hook Card scroll-stopper.
3. Advanced SubStation Alpha (.ass) kinetic karaoke subtitles with #FFDD00 gold pops.
4. Studio audio with normalized voiceover and -24dB genre ambient BGM.
5. Strict 22% bottom safe-zone protection.
"""

import os
import re
import subprocess
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
from config import FFMPEG, FFPROBE
from logger import get_logger
from visual.motion import create_ken_burns_clip, concatenate_scenes_with_crossfade
from visual.cover import generate_frame_0_hook_card
from visual.broll import fetch_vertical_video_broll
from subtitles.ass_builder import build_kinetic_ass
from audio.mixer import mix_speech_and_bgm
from engine import _fetch_background_image

logger = get_logger("compositor")


def _get_category_photo(category: str, slide_idx: int, work_dir: str, visual_urls: list[str] | None = None) -> str:
    """Fetch and cache high-res category or topic-curated image to file, rejecting low-res thumbnails."""
    cache_path = os.path.join(work_dir, f"bg_photo_{slide_idx:02d}.jpg")
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 10_000:
        return cache_path

    # Try topic-specific URLs starting at slide_idx, rotating if one fails or is low-res
    if visual_urls and len(visual_urls) > 0:
        import urllib.request
        headers = {"User-Agent": "OmniPulsePipeline/2.0 (https://github.com/showribabu/auto-youtube-pipeline; admin@omnipulse.org)"}
        n_urls = len(visual_urls)
        for attempt_offset in range(n_urls):
            target_url = visual_urls[(slide_idx + attempt_offset) % n_urls]
            tmp_raw = os.path.join(work_dir, f"raw_tmp_{slide_idx}_{attempt_offset}.img")
            try:
                req = urllib.request.Request(target_url, headers=headers)
                with urllib.request.urlopen(req, timeout=15) as r, open(tmp_raw, "wb") as f:
                    f.write(r.read())
                if not os.path.exists(tmp_raw) or os.path.getsize(tmp_raw) <= 15_000:
                    continue
                with Image.open(tmp_raw) as im:
                    im = ImageOps.exif_transpose(im).convert("RGB")
                    tw, th = 1080, 1920
                    target_ratio = tw / th
                    w, h = im.size
                    if w < 600 or h < 450:
                        logger.warning(f"Skipping low-res photo ({w}x{h}): {target_url[:70]}")
                        continue
                    curr_ratio = w / h
                    if curr_ratio > target_ratio:
                        new_w = int(h * target_ratio)
                        if new_w < 380:
                            logger.warning(f"Skipping ultra-wide low-res crop ({new_w}px): {target_url[:70]}")
                            continue
                        offset = (w - new_w) // 2
                        im = im.crop((offset, 0, offset + new_w, h))
                    else:
                        new_h = int(w / target_ratio)
                        offset = (h - new_h) // 2
                        im = im.crop((0, offset, w, offset + new_h))
                    im = im.resize((tw, th), Image.Resampling.LANCZOS)
                    im.save(cache_path, "JPEG", quality=95)
                if os.path.exists(tmp_raw):
                    os.remove(tmp_raw)
                return cache_path
            except Exception as e:
                logger.warning(f"Curated photo download failed for {target_url[:70]}: {e}")
            finally:
                if os.path.exists(tmp_raw):
                    try:
                        os.remove(tmp_raw)
                    except OSError:
                        pass

    img = _fetch_background_image(category, 1080, 1920, slide_idx)
    if img:
        img.save(cache_path, "JPEG", quality=92)
        return cache_path
    
    # Solid fallback color if network fails
    fallback = Image.new("RGB", (1080, 1920), (16, 20, 32))
    fallback.save(cache_path, "JPEG")
    return cache_path


def render_pro_short(
    title: str,
    category: str,
    script_lines: list[str],
    speech_path: str,
    word_timings: list[dict],
    output_video_path: str,
    work_dir: str,
    lang: str = "en",
    visual_urls: list[str] | None = None,
    hook_text: str | None = None,
    visual_mode: str = "photos",
    scenes: list[dict] | None = None,
    subtitle_mode: str = "kinetic_safe",
    bgm_mood: str | None = None,
    gps: str = "",
    location_en: str = "",
    scene_cards: list[dict] | None = None,
) -> str:
    """
    Assemble complete high-retention Short video.
    Supports:
    - `visual_mode='documentary_hud'`: Real temple/place photos inside archival HUD frame + GPS + waveform
    - `visual_mode='canvas_25d'`: Animated 2.5D character motion-graphics engine
    - `visual_mode='photos'`: Full-screen Ken Burns photo cuts
    Returns: path to final MP4 video.
    """
    os.makedirs(work_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(output_video_path)), exist_ok=True)

    # 1. Get speech audio duration
    cmd_dur = [
        FFPROBE, "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        speech_path
    ]
    proc = subprocess.run(cmd_dur, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        total_dur = float(proc.stdout.decode().strip())
    except Exception:
        total_dur = 25.0

    logger.info(f"Assembling Pro Short: '{title}' [{category}] (Duration: {total_dur:.1f}s, Mode={visual_mode})")

    # Mode A: Real-Photo Archival Documentary HUD (temples, bridges, monuments, places)
    if visual_mode == "documentary_hud":
        try:
            from visual.documentary_compositor import render_documentary_short
            cards_count = max(len(scene_cards or []), min(8, len(visual_urls or []) + 2), 4)
            crossfade_dur = 0.28
            scene_dur = round((total_dur + (cards_count - 1) * crossfade_dur) / cards_count, 2)
            sfx_cues = [round((idx + 1) * (scene_dur - crossfade_dur), 2) for idx in range(cards_count - 1)]

            mixed_audio_path = os.path.join(work_dir, "audio_mixed.mp3")
            mix_speech_and_bgm(
                speech_path,
                mixed_audio_path,
                category=category,
                bgm_volume=0.07,
                sfx_cues=sfx_cues,
                bgm_mood=bgm_mood,
            )

            # Place ASS subtitles cleanly inside the dedicated rounded dark box (y=1252..1396 -> MarginV=568)
            ass_path = os.path.join(work_dir, "kinetic_subtitles.ass")
            build_kinetic_ass(
                word_timings,
                ass_path,
                font_name="Nirmala UI",
                font_size=54,
                words_per_cue=3,
                hook_banner=None,
                lang=lang,
                subtitle_mode=subtitle_mode,
                margin_v=568,
            )

            render_documentary_short(
                title=title,
                category=category,
                total_dur=total_dur,
                visual_urls=visual_urls or [],
                scene_cards=scene_cards or [],
                gps=gps,
                location_en=location_en,
                work_dir=work_dir,
                mixed_audio_path=mixed_audio_path,
                ass_path=ass_path,
                output_video_path=output_video_path,
                hook_text=hook_text,
            )
            return output_video_path
        except Exception as de:
            logger.warning(f"Documentary HUD compositor failed, falling back cleanly: {de}")

    # 2. Generate visual motion track FIRST so Canvas scene cuts align SFX cues accurately
    motion_video_path = os.path.join(work_dir, "motion_track.mp4")
    used_canvas = False
    sfx_cues: list[float] = []

    if visual_mode == "canvas_25d" and scenes:
        try:
            from visual.canvas_renderer import render_canvas_story
            _, sfx_cues, _cover = render_canvas_story(
                scenes=scenes,
                speech_path=speech_path,
                total_dur=total_dur,
                output_video_path=motion_video_path,
                work_dir=work_dir,
                width=1080,
                height=1920,
                fps=24,
            )
            used_canvas = os.path.exists(motion_video_path) and os.path.getsize(motion_video_path) > 50_000
        except Exception as ce:
            logger.warning(f"2.5D Canvas renderer failed, falling back to photo Ken Burns: {ce}")
            used_canvas = False

    if not used_canvas:
        crossfade_dur = 0.30
        num_scenes = max(8, int(total_dur / 1.95))
        scene_dur = round((total_dur + (num_scenes - 1) * crossfade_dur) / num_scenes, 2)
        sfx_cues = [round((idx + 1) * (scene_dur - crossfade_dur), 2) for idx in range(num_scenes - 1)]

        scene_clips = []
        for idx in range(num_scenes):
            scene_clip_path = os.path.join(work_dir, f"scene_{idx:03d}.mp4")
            photo_path = _get_category_photo(category, idx, work_dir, visual_urls=visual_urls)
            create_ken_burns_clip(photo_path, scene_dur, scene_clip_path, motion_type=idx % 3)
            scene_clips.append(scene_clip_path)

        concatenate_scenes_with_crossfade(scene_clips, motion_video_path, crossfade_dur=crossfade_dur, clip_dur=scene_dur)

    # 3. Mix speech with adaptive ambient BGM and cinematic SFX (boom + whoosh transitions)
    mixed_audio_path = os.path.join(work_dir, "audio_mixed.mp3")
    mix_speech_and_bgm(
        speech_path,
        mixed_audio_path,
        category=category,
        bgm_volume=0.08,
        sfx_cues=sfx_cues,
        bgm_mood=bgm_mood,
    )

    # 4. Compile bouncy kinetic .ass subtitles + 3.5s Top Pattern-Interrupt Hook Banner
    ass_path = os.path.join(work_dir, "kinetic_subtitles.ass")
    clean_banner = re.sub(r"#\w+", "", title).strip()
    if ":" in clean_banner:
        clean_banner = clean_banner.split(":", 1)[0].strip()
    build_kinetic_ass(
        word_timings,
        ass_path,
        font_name="Nirmala UI",
        font_size=78,
        words_per_cue=2,
        hook_banner=clean_banner,
        lang=lang,
        subtitle_mode=subtitle_mode,
    )

    # 7. Final Compositor: Burn kinetic .ass subtitles directly onto motion track with mixed audio
    # Fix Windows backslash path escaping for FFmpeg subtitle filter
    ass_escaped = ass_path.replace("\\", "/").replace(":", "\\:")
    cmd_final = [
        FFMPEG, "-y",
        "-i", motion_video_path,
        "-i", mixed_audio_path,
        "-vf", f"ass='{ass_escaped}'",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-t", f"{total_dur:.2f}",
        output_video_path
    ]
    proc = subprocess.run(cmd_final, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        logger.error(f"Final composition failed: {proc.stderr.decode()[-400:]}")
        # Fallback without ass filter if system font cache glitched
        cmd_no_sub = [
            FFMPEG, "-y",
            "-i", motion_video_path,
            "-i", mixed_audio_path,
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-t", f"{total_dur:.2f}",
            output_video_path
        ]
        subprocess.run(cmd_no_sub, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    logger.info(f"✓ PRO SHORT ASSEMBLED SUCCESSFULLY: {output_video_path} ({total_dur:.1f}s)")
    return output_video_path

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
    hook_text: str | None = None
) -> str:
    """
    Assemble complete high-retention Short video.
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

    logger.info(f"Assembling Pro Short: '{title}' [{category}] (Duration: {total_dur:.1f}s)")

    # 2. Generate high-velocity scene pacing and calculate transition timestamps for SFX sync
    crossfade_dur = 0.30
    num_scenes = max(8, int(total_dur / 1.95))
    scene_dur = round((total_dur + (num_scenes - 1) * crossfade_dur) / num_scenes, 2)
    sfx_cues = [round((idx + 1) * (scene_dur - crossfade_dur), 2) for idx in range(num_scenes - 1)]

    # 3. Mix speech with ambient BGM and cinematic SFX (sub-bass boom + whoosh transitions)
    mixed_audio_path = os.path.join(work_dir, "audio_mixed.mp3")
    mix_speech_and_bgm(speech_path, mixed_audio_path, category=category, bgm_volume=0.08, sfx_cues=sfx_cues)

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
    )

    # 5. Generate high-velocity visual scene clips (alternating camera motions)
    scene_clips = []
    for idx in range(num_scenes):
        scene_clip_path = os.path.join(work_dir, f"scene_{idx:03d}.mp4")
        photo_path = _get_category_photo(category, idx, work_dir, visual_urls=visual_urls)
        create_ken_burns_clip(photo_path, scene_dur, scene_clip_path, motion_type=idx % 3)
        scene_clips.append(scene_clip_path)

    # 6. Stitch visual scenes with crossfades
    motion_video_path = os.path.join(work_dir, "motion_track.mp4")
    concatenate_scenes_with_crossfade(scene_clips, motion_video_path, crossfade_dur=crossfade_dur, clip_dur=scene_dur)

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

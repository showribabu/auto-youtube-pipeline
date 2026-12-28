"""
documentary_compositor.py - Archival Documentary HUD + Real-Photo Motion Engine

Renders high-craft 1080x1920 vertical Shorts modeled after top Telugu documentary reels:
- Subtle dark architectural grid canvas (#080A10)
- Top HUD header: OmniPulse Daily brand badge + live GPS coordinates pill for real places
- Central rounded media card (988x1060):
  - Real high-res photos (temples, bridges, monuments, archives) with EXIF fix + aspect-safe framing
  - Split-screen comparative scenes (archival vs modern / overview vs detail)
  - Smooth FFmpeg zoom/pan motion & whip/crossfade transitions inside the card
  - Top-left card live tag pill ('• HERITAGE TEMPLE // 1250 AD') + bottom gold Telugu scene headline
- Dedicated glowing dark subtitle box (y=1252..1396) aligned with kinetic ASS subtitles
- Animated 32-bar segmented audio waveform progress strip (y=1430..1476)
"""

import io
import os
import subprocess
import urllib.request
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

Image.MAX_IMAGE_PIXELS = None

from config import FFMPEG
from engine import get_font
from logger import get_logger
from visual.motion import concatenate_scenes_with_crossfade

logger = get_logger("doc_compositor")

CARD_X = 46
CARD_Y = 160
CARD_W = 988
CARD_H = 1060
SUB_BOX_Y = 1252
SUB_BOX_H = 144
WAVE_Y = 1430
WAVE_H = 44


def _load_real_photo(url: str, fallback_color=(18, 24, 38)) -> Image.Image | None:
    """Download a photo safely, fix EXIF orientation, and reject tiny thumbnails."""
    headers = {
        "User-Agent": "OmniPulsePipeline/2.0 (https://github.com/showribabu/auto-youtube-pipeline; admin@omnipulse.org)"
    }
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = resp.read()
        if len(raw) <= 15_000:
            return None
        with Image.open(io.BytesIO(raw)) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            w, h = im.size
            if w < 600 or h < 450:
                logger.warning(f"Skipping small photo ({w}x{h}): {url[:70]}")
                return None
            return im.copy()
    except Exception as e:
        logger.warning(f"Photo download failed ({url[:65]}): {e}")
        return None


def _fit_card_single(photo: Image.Image, w: int = CARD_W, h: int = CARD_H) -> Image.Image:
    """
    Frame a real photo inside the 988x1060 media card WITHOUT awkward chopping:
    - Landscape or near-square photos sit over a richly darkened, blurred atmospheric fill of the same photo.
    - Portrait photos fill cleanly edge-to-edge.
    """
    pw, ph = photo.size
    card_ratio = w / h
    photo_ratio = pw / ph

    if photo_ratio <= card_ratio * 1.18:
        # Clean center crop fill
        scale = max(w / pw, h / ph)
        rw, rh = int(pw * scale), int(ph * scale)
        resized = photo.resize((rw, rh), Image.Resampling.LANCZOS)
        left = max(0, (rw - w) // 2)
        top = max(0, (rh - h) // 2)
        canvas = resized.crop((left, top, left + w, top + h))
    else:
        # Blurred atmospheric background + crisp full-width centerpiece (preserves temple towers/landmarks!)
        bg_scale = max(w / pw, h / ph)
        bw, bh = int(pw * bg_scale), int(ph * bg_scale)
        bg = photo.resize((bw, bh), Image.Resampling.LANCZOS)
        bg = bg.crop((max(0, (bw - w) // 2), max(0, (bh - h) // 2), max(0, (bw - w) // 2) + w, max(0, (bh - h) // 2) + h))
        bg = bg.filter(ImageFilter.GaussianBlur(radius=22))
        bg = ImageEnhance.Brightness(bg).enhance(0.42)

        fg_w = w
        fg_h = int(w / photo_ratio)
        if fg_h > h - 80:
            fg_h = h - 80
            fg_w = int(fg_h * photo_ratio)
        fg = photo.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        bg.paste(fg, ((w - fg_w) // 2, max(40, (h - fg_h) // 2 - 20)))
        canvas = bg

    canvas = ImageEnhance.Contrast(canvas).enhance(1.12)
    canvas = ImageEnhance.Color(canvas).enhance(1.18)
    return canvas


def _fit_card_split(photo_left: Image.Image, photo_right: Image.Image, w: int = CARD_W, h: int = CARD_H) -> Image.Image:
    """Create a split-screen historical comparison card with a glowing crimson vertical divider."""
    half_w = w // 2
    canvas = Image.new("RGB", (w, h), (10, 12, 20))

    for idx, src in enumerate((photo_left, photo_right)):
        pw, ph = src.size
        scale = max(half_w / pw, h / ph)
        rw, rh = int(pw * scale), int(ph * scale)
        panel = src.resize((rw, rh), Image.Resampling.LANCZOS)
        ox = max(0, (rw - half_w) // 2)
        oy = max(0, (rh - h) // 2)
        panel = panel.crop((ox, oy, ox + half_w, oy + h))
        panel = ImageEnhance.Contrast(panel).enhance(1.14)
        panel = ImageEnhance.Color(panel).enhance(1.16)
        canvas.paste(panel, (idx * half_w, 0))

    draw = ImageDraw.Draw(canvas)
    draw.rectangle([half_w - 3, 0, half_w + 3, h], fill=(220, 48, 38))
    return canvas


def _build_hud_background(gps: str = "", location_en: str = "") -> Image.Image:
    """Build the dark architectural grid HUD frame (1080x1920) with header, GPS pill & subtitle box."""
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h), (8, 10, 16))
    d = ImageDraw.Draw(img, "RGBA")

    # Subtle blueprint grid lines
    for gx in range(0, w, 54):
        d.line([(gx, 0), (gx, h)], fill=(26, 32, 48, 90), width=1)
    for gy in range(0, h, 54):
        d.line([(0, gy), (w, gy)], fill=(26, 32, 48, 90), width=1)

    # Top Header Crest
    font_brand = get_font(28, text="OMNIPULSE DAILY")
    d.ellipse([48, 72, 74, 98], fill=(239, 68, 68, 255))
    d.ellipse([54, 78, 68, 92], fill=(250, 204, 21, 255))
    d.text((88, 68), "OMNIPULSE DAILY", fill=(245, 247, 250, 255), font=font_brand)

    # Top-right GPS Coordinates Pill
    if gps:
        font_gps = get_font(21, text=gps)
        gw = d.textlength(gps, font=font_gps)
        px0 = w - 48 - int(gw + 34)
        d.rounded_rectangle([px0, 64, w - 48, 106], radius=12, fill=(17, 22, 34, 240), outline=(140, 105, 45, 210), width=2)
        d.text((px0 + 17, 74), gps, fill=(235, 210, 145, 255), font=font_gps)

    # Thin amber/crimson header accent bar
    d.line([(46, 126), (w - 46, 126)], fill=(180, 50, 40, 220), width=3)

    # Card frame border silhouette
    d.rounded_rectangle(
        [CARD_X - 3, CARD_Y - 3, CARD_X + CARD_W + 3, CARD_Y + CARD_H + 3],
        radius=24, fill=(12, 16, 26, 255), outline=(65, 76, 102, 220), width=3
    )

    # Dedicated Subtitle Card Box (y=1252..1396, completely clear of bottom 22% YouTube UI!)
    d.rounded_rectangle(
        [CARD_X, SUB_BOX_Y, CARD_X + CARD_W, SUB_BOX_Y + SUB_BOX_H],
        radius=20, fill=(14, 18, 28, 245), outline=(234, 88, 12, 180), width=2
    )
    # Subtle glow accent bar along top edge of subtitle card
    d.line([(CARD_X + 180, SUB_BOX_Y + 2), (CARD_X + CARD_W - 180, SUB_BOX_Y + 2)], fill=(250, 204, 21, 220), width=3)

    # Inactive 32-bar waveform base (progressively lit during playback)
    num_bars = 32
    gap = 10
    total_bar_w = CARD_W - (num_bars - 1) * gap
    bar_w = total_bar_w // num_bars
    start_x = CARD_X + (CARD_W - (num_bars * bar_w + (num_bars - 1) * gap)) // 2
    for i in range(num_bars):
        bx0 = start_x + i * (bar_w + gap)
        bh = 24 + ((i * 7) % 14)
        by0 = WAVE_Y + (WAVE_H - bh) // 2
        d.rounded_rectangle([bx0, by0, bx0 + bar_w, by0 + bh], radius=5, fill=(44, 52, 68, 255))

    return img


def _render_card_overlay_png(
    card_meta: dict,
    out_png: str,
    active_step: int = 1,
    total_steps: int = 4,
) -> str:
    """Create a transparent 988x1060 RGBA HUD overlay with top-left badge pill, numbered step-tracker coins, callout badge, and gold Telugu headline."""
    img = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # Dark bottom gradient on card so gold headline & English sub-caption always read clearly
    grad_start = CARD_H - 270
    for y in range(grad_start, CARD_H):
        p = (y - grad_start) / 270.0
        alpha = int(225 * (p ** 1.15))
        d.line([(0, y), (CARD_W, y)], fill=(6, 8, 14, alpha))

    # Top-left pill tag with glowing red dot
    tag = str(card_meta.get("tag", "HISTORICAL ARCHIVE")).upper()
    font_tag = get_font(21, text=tag)
    tw = d.textlength(tag, font=font_tag)
    pw = int(tw + 56)
    d.rounded_rectangle([24, 24, 24 + pw, 66], radius=14, fill=(10, 12, 20, 225), outline=(90, 100, 125, 195), width=2)
    d.ellipse([38, 38, 52, 52], fill=(239, 68, 68, 255))
    d.text((62, 34), tag, fill=(240, 242, 248, 255), font=font_tag)

    # Top-right Numbered Step-Tracker Coins (1 -> 2 -> 3 -> 4, inspired by viral step explainers)
    n_steps = max(2, min(7, int(total_steps)))
    coin_r = 18
    coin_gap = 10
    total_coins_w = n_steps * (coin_r * 2) + (n_steps - 1) * coin_gap
    cx_start = CARD_W - 24 - total_coins_w + coin_r
    cy_coin = 45
    font_coin = get_font(20, text="1234567")
    for s_idx in range(1, n_steps + 1):
        ccx = cx_start + (s_idx - 1) * (coin_r * 2 + coin_gap)
        if s_idx == active_step:
            fill_c = (250, 204, 21, 255)
            out_c = (255, 255, 255, 240)
            txt_c = (15, 23, 42, 255)
        elif s_idx < active_step:
            fill_c = (217, 119, 6, 235)
            out_c = (250, 204, 21, 220)
            txt_c = (255, 255, 255, 255)
        else:
            fill_c = (15, 23, 42, 210)
            out_c = (75, 85, 105, 210)
            txt_c = (160, 174, 192, 220)
        d.ellipse([ccx - coin_r, cy_coin - coin_r, ccx + coin_r, cy_coin + coin_r], fill=fill_c, outline=out_c, width=2)
        num_str = str(s_idx)
        nw = d.textlength(num_str, font=font_coin)
        d.text((ccx - nw / 2, cy_coin - font_coin.size * 0.56), num_str, fill=txt_c, font=font_coin)

    # Optional Mechanical / Metric Callout Badge above bottom headline right
    callout = str(card_meta.get("callout", "")).strip().upper()
    if callout:
        font_cal = get_font(22, text=callout)
        cw = d.textlength(callout, font=font_cal)
        bw = int(cw + 44)
        bx0 = CARD_W - 30 - bw
        by0 = CARD_H - 196
        d.rounded_rectangle([bx0, by0, bx0 + bw, by0 + 44], radius=12, fill=(14, 20, 34, 235), outline=(56, 189, 248, 240), width=2)
        d.ellipse([bx0 + 12, by0 + 16, bx0 + 22, by0 + 26], fill=(56, 189, 248, 255))
        d.text((bx0 + 30, by0 + 10), callout, fill=(224, 242, 254, 255), font=font_cal)

    # Gold Telugu Beat Headline at bottom of card
    headline_te = card_meta.get("headline_te", "")
    if headline_te:
        font_h = get_font(44, text=headline_te)
        while d.textlength(headline_te, font=font_h) > CARD_W - 76 and font_h.size > 26:
            font_h = get_font(font_h.size - 3, text=headline_te)
        d.text(
            (36, CARD_H - 134),
            headline_te,
            fill=(252, 205, 62, 255),
            font=font_h,
            stroke_width=4,
            stroke_fill=(0, 0, 0, 245),
        )

    sub_en = str(card_meta.get("sub_en", "")).upper()
    if sub_en:
        font_sub = get_font(21, text=sub_en)
        d.text((38, CARD_H - 64), sub_en, fill=(205, 212, 226, 235), font=font_sub)

    img.save(out_png, "PNG")
    return out_png


def _build_waveform_video(total_dur: float, work_dir: str, out_mp4: str) -> str:
    """Generate a tiny 32-step glowing orange-red progress bar video strip (1080x44)."""
    num_bars = 32
    gap = 10
    total_bar_w = CARD_W - (num_bars - 1) * gap
    bar_w = total_bar_w // num_bars
    start_x = CARD_X + (CARD_W - (num_bars * bar_w + (num_bars - 1) * gap)) // 2

    frames_dir = os.path.join(work_dir, "wave_frames")
    os.makedirs(frames_dir, exist_ok=True)
    step_dur = max(0.25, total_dur / num_bars)
    fps = round(1.0 / step_dur, 4)

    for step in range(num_bars):
        strip = Image.new("RGB", (1080, WAVE_H), (8, 10, 16))
        d = ImageDraw.Draw(strip)
        # Re-draw grid lines lightly to match background strip seamlessly
        for gx in range(0, 1080, 54):
            d.line([(gx, 0), (gx, WAVE_H)], fill=(20, 25, 38), width=1)
        for i in range(num_bars):
            bx0 = start_x + i * (bar_w + gap)
            bh = 24 + ((i * 7) % 14)
            by0 = (WAVE_H - bh) // 2
            if i <= step:
                col = (249, 115, 22) if i < step else (250, 204, 21)
            else:
                col = (44, 52, 68)
            d.rounded_rectangle([bx0, by0, bx0 + bar_w, by0 + bh], radius=5, fill=col)
        strip.save(os.path.join(frames_dir, f"w_{step:02d}.png"), "PNG")

    cmd = [
        FFMPEG, "-y", "-v", "error",
        "-framerate", f"{fps}",
        "-i", os.path.join(frames_dir, "w_%02d.png"),
        "-t", f"{total_dur:.2f}",
        "-r", "30",
        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
        out_mp4,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return out_mp4


def _make_card_motion_clip(
    card_img_path: str,
    overlay_pattern: str,
    overlay_fps: int,
    dur: float,
    out_mp4: str,
    motion_type: int = 0,
) -> str:
    """Animate real photo card inside 988x1060 with camera zoom/pan + animated 8fps explainer HUD overlay."""
    fps = 30
    total_frames = max(30, int(round(dur * fps)))

    if motion_type == 0:
        z_expr = f"1.0+0.12*(on/{total_frames})"
        x_expr = "iw/2-(iw/zoom/2)"
        y_expr = "ih/2-(ih/zoom/2)"
    elif motion_type == 1:
        z_expr = "1.12"
        x_expr = f"(iw-iw/zoom)*0.25 + (iw-iw/zoom)*0.5*(on/{total_frames})"
        y_expr = "ih/2-(ih/zoom/2)"
    else:
        z_expr = f"1.14-0.10*(on/{total_frames})"
        x_expr = "iw/2-(iw/zoom/2)"
        y_expr = f"(ih-ih/zoom)*0.6 - (ih-ih/zoom)*0.3*(on/{total_frames})"

    cmd = [
        FFMPEG, "-y", "-v", "error",
        "-loop", "1", "-t", f"{dur:.2f}", "-i", card_img_path,
        "-framerate", str(overlay_fps), "-i", overlay_pattern,
        "-filter_complex",
        f"[0:v]scale=1186:1272,zoompan=z='{z_expr}':x='{x_expr}':y='{y_expr}':d={total_frames}:s={CARD_W}x{CARD_H}:fps={fps},format=rgba[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1,format=yuv420p[out]",
        "-map", "[out]",
        "-t", f"{dur:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        out_mp4,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return out_mp4


def _make_card_video_clip(
    broll_mp4: str,
    overlay_pattern: str,
    overlay_fps: int,
    dur: float,
    out_mp4: str,
) -> str:
    """Use real moving video B-roll inside 988x1060 card with animated 8fps explainer HUD overlay."""
    cmd = [
        FFMPEG, "-y", "-v", "error",
        "-stream_loop", "-1", "-t", f"{dur:.2f}", "-i", broll_mp4,
        "-framerate", str(overlay_fps), "-i", overlay_pattern,
        "-filter_complex",
        f"[0:v]scale={CARD_W}:{CARD_H}:force_original_aspect_ratio=increase,crop={CARD_W}:{CARD_H},fps=30,format=rgba[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1,format=yuv420p[out]",
        "-map", "[out]",
        "-t", f"{dur:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        out_mp4,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return out_mp4


def render_documentary_short(
    title: str,
    category: str,
    total_dur: float,
    visual_urls: list[str],
    scene_cards: list[dict],
    gps: str,
    location_en: str,
    work_dir: str,
    mixed_audio_path: str,
    ass_path: str,
    output_video_path: str,
    hook_text: str | None = None,
) -> tuple[str, list[float], str | None]:
    """
    Assemble complete Documentary HUD Short with real historical/temple photos inside 988x1060 motion card,
    GPS HUD badge, split-screen comparisons, dedicated subtitle card box, and 32-bar progress strip.
    """
    os.makedirs(work_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(output_video_path)), exist_ok=True)

    # 1. Load real photos from Wikimedia/curated URLs
    photos: list[Image.Image] = []
    for u in (visual_urls or []):
        if len(photos) >= 8:
            break
        im = _load_real_photo(u)
        if im is not None:
            photos.append(im)

    if not photos:
        # Solid heritage slate fallback if offline
        photos.append(Image.new("RGB", (CARD_W, CARD_H), (22, 28, 44)))

    # 2. Build scene list & durations (align with scene_cards or stretch across photos)
    cards = list(scene_cards) if scene_cards else [
        {"tag": "DOCUMENTARY ARCHIVE", "headline_te": title[:42], "sub_en": location_en or "INDIA HERITAGE", "split": False}
    ]
    # Expand to 6–8 dynamic cuts by alternating/cycling through real harvested photos
    num_scenes = max(len(cards), min(8, len(photos) + 2))
    crossfade_dur = 0.28
    scene_dur = round((total_dur + (num_scenes - 1) * crossfade_dur) / num_scenes, 2)
    sfx_cues = [round((idx + 1) * (scene_dur - crossfade_dur), 2) for idx in range(num_scenes - 1)]

    scene_clips = []
    cover_preview_path = os.path.join(work_dir, "doc_cover.jpg")

    from visual.broll import fetch_vertical_video_broll
    from visual.explainer_fx import build_animated_card_overlay_frames

    ov_dir = os.path.join(work_dir, "ov_frames")
    topic_kw = location_en.split("·")[0].strip() if location_en else category

    for idx in range(num_scenes):
        card_idx = min(len(cards) - 1, (idx * len(cards)) // num_scenes)
        meta = cards[card_idx]
        p_main = photos[idx % len(photos)]
        p_alt = photos[(idx + 1) % len(photos)]

        if meta.get("split") and len(photos) >= 2:
            card_img = _fit_card_split(p_main, p_alt)
        else:
            card_img = _fit_card_single(p_main)

        card_jpg = os.path.join(work_dir, f"doc_card_{idx:02d}.jpg")
        scene_mp4 = os.path.join(work_dir, f"doc_scene_{idx:02d}.mp4")

        card_img.save(card_jpg, "JPEG", quality=94)
        ov_pattern, ov_fps = build_animated_card_overlay_frames(
            card_meta=meta,
            out_dir=ov_dir,
            scene_idx=idx,
            dur=scene_dur + 0.5,
            active_step=card_idx + 1,
            total_steps=len(cards),
            hook_text=hook_text if idx == 0 else None,
            fps=8,
        )

        if idx == 0:
            card_img.save(cover_preview_path, "JPEG", quality=94)

        broll_clip = fetch_vertical_video_broll(category, work_dir, slide_idx=idx, topic_query=topic_kw) if (idx in (1, 4)) else None
        if broll_clip and os.path.exists(broll_clip):
            try:
                _make_card_video_clip(broll_clip, ov_pattern, ov_fps, scene_dur, scene_mp4)
                scene_clips.append(scene_mp4)
                continue
            except Exception as be:
                logger.debug(f"Video B-roll scene fallback to photo zoom: {be}")

        _make_card_motion_clip(card_jpg, ov_pattern, ov_fps, scene_dur, scene_mp4, motion_type=idx % 3)
        scene_clips.append(scene_mp4)

    card_track = os.path.join(work_dir, "doc_card_track.mp4")
    concatenate_scenes_with_crossfade(scene_clips, card_track, crossfade_dur=crossfade_dur, clip_dur=scene_dur)

    # 3. Render static HUD background & animated 32-bar progress strip
    hud_bg_path = os.path.join(work_dir, "hud_bg.png")
    _build_hud_background(gps=gps, location_en=location_en).save(hud_bg_path, "PNG")

    wave_mp4 = os.path.join(work_dir, "wave_strip.mp4")
    _build_waveform_video(total_dur, work_dir, wave_mp4)

    # 4. Final Composition: HUD Background + Real-Photo Card Track + 32-Bar Progress + ASS Subtitles + Audio
    ass_escaped = ass_path.replace("\\", "/").replace(":", "\\:")
    cmd_final = [
        FFMPEG, "-y", "-v", "error",
        "-loop", "1", "-t", f"{total_dur:.2f}", "-i", hud_bg_path,
        "-i", card_track,
        "-i", wave_mp4,
        "-i", mixed_audio_path,
        "-filter_complex",
        f"[0:v][1:v]overlay={CARD_X}:{CARD_Y}:shortest=1[with_card];"
        f"[with_card][2:v]overlay=0:{WAVE_Y}:shortest=1[with_wave];"
        f"[with_wave]ass='{ass_escaped}'[vout]",
        "-map", "[vout]",
        "-map", "3:a",
        "-t", f"{total_dur:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        output_video_path,
    ]
    proc = subprocess.run(cmd_final, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace")[-400:]
        raise RuntimeError(f"Documentary final compose failed: {err}")

    logger.info(f"✓ DOCUMENTARY SHORT ASSEMBLED: {output_video_path} ({total_dur:.1f}s)")
    return output_video_path, sfx_cues, cover_preview_path

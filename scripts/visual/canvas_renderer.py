"""
canvas_renderer.py - Headless Chromium 2.5D Canvas Motion-Graphics Renderer

Drives templates/motion_engine.html deterministically frame-by-frame via Playwright
and streams crisp frames directly into FFmpeg H.264 — delivering smooth virtual 3D
camera motion, layered parallax, animated Flashman / AI-human character rigs with
real voice-envelope lip sync, and continuous match-cut transitions with zero dropped
frames on both Windows and Ubuntu GitHub Actions runners.
"""

import base64
import json
import os
import shutil
import struct
import subprocess
import urllib.request
from pathlib import Path
from urllib.parse import quote

from config import BASE_DIR, FFMPEG
from logger import get_logger

logger = get_logger("canvas_renderer")

BACKDROP_IMAGE_URLS = {
    "storm_city": "https://images.unsplash.com/photo-1519501025264-65ba15a82390?w=1080&h=1920&fit=crop",
    "neon_lab": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=1080&h=1920&fit=crop",
    "deep_space": "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=1080&h=1920&fit=crop",
    "clockwork_void": "https://images.unsplash.com/photo-1508962914676-134849a727f0?w=1080&h=1920&fit=crop",
    "sunset_horizon": "https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=1080&h=1920&fit=crop",
    "forest_night": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1080&h=1920&fit=crop",
    "ocean_abyss": "https://images.unsplash.com/photo-1551244072-5d12893278ab?w=1080&h=1920&fit=crop",
    "ancient_fort": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Fort_warangal11.jpg",
    "golden_temple": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Front_side_of_Veerabhadra_Temple%2C_Lepakshi.jpg",
    "courtroom": "https://upload.wikimedia.org/wikipedia/commons/e/e0/Hampi%2C_Vittala_Temple%2C_chariot_%289881832023%29.jpg",
}

CHARACTER_IMAGE_URLS = {
    "ai_entity": "https://images.unsplash.com/photo-1531746790731-6c087fecd65a?w=720&h=720&fit=crop",
    "hero_human": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=720&h=720&fit=crop",
    "scientist": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=720&h=720&fit=crop",
    "detective": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=720&h=720&fit=crop",
    "astronaut": "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=720&h=720&fit=crop",
}


def _fetch_data_uri(url: str) -> str | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "OmniPulsePipeline/2.0"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read()
        if len(raw) < 8000:
            return None
        b64 = base64.b64encode(raw).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"
    except Exception:
        return None


def _build_canvas_image_assets(scenes: list[dict]) -> dict[str, str]:
    """Prefetch backdrop & photorealistic AI-human/scientist portrait assets as compact data URIs."""
    assets: dict[str, str] = {}
    needed_bgs = {sc.get("backdrop", "") for sc in scenes if sc.get("backdrop")}
    needed_chars = {sc.get("character", "") for sc in scenes if sc.get("character")}

    for bg in needed_bgs:
        u = BACKDROP_IMAGE_URLS.get(bg)
        if u:
            uri = _fetch_data_uri(u)
            if uri:
                assets[f"bg_{bg}"] = uri

    for ch in needed_chars:
        # Leave Flashman as dynamic glowing cape/lightning superhero rig, use real/AI portraits for human/AI/scientist roles
        if ch == "flashman":
            continue
        u = CHARACTER_IMAGE_URLS.get(ch)
        if u:
            uri = _fetch_data_uri(u)
            if uri:
                assets[f"char_{ch}"] = uri

    logger.info(f"Preloaded {len(assets)} photorealistic backdrop & AI-human image assets for HTML5 Canvas")
    return assets


def _extract_voice_envelope(speech_path: str, duration: float, sample_hz: int = 20) -> list[float]:
    """Extract normalized speech RMS amplitude envelope at `sample_hz` points/sec via FFmpeg."""
    if not FFMPEG or not os.path.exists(speech_path):
        return []

    cmd = [
        FFMPEG, "-v", "error",
        "-i", speech_path,
        "-ac", "1", "-ar", "4000",
        "-f", "s16le", "-",
    ]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0 or not proc.stdout:
        return []

    pcm = proc.stdout
    total_samples = len(pcm) // 2
    if total_samples == 0:
        return []

    chunk_samples = max(1, 4000 // sample_hz)
    envelope = []
    peak = 1.0
    for offset in range(0, total_samples, chunk_samples):
        end = min(total_samples, offset + chunk_samples)
        slice_bytes = pcm[offset * 2 : end * 2]
        n = len(slice_bytes) // 2
        if n <= 0:
            continue
        vals = struct.unpack(f"<{n}h", slice_bytes)
        avg_abs = sum(abs(v) for v in vals) / n
        envelope.append(avg_abs)
        if avg_abs > peak:
            peak = avg_abs

    if peak <= 1.0:
        return []
    return [round(min(1.0, v / (peak * 0.65)), 3) for v in envelope]


def _resolve_browser_executable() -> str | None:
    """Find system Chromium/Chrome/Edge if present; otherwise let Playwright use its managed Chromium."""
    candidates = [
        os.getenv("PLAYWRIGHT_CHROME_PATH", ""),
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/usr/bin/google-chrome",
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    for cmd_name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(cmd_name)
        if found:
            return found
    return None


def render_canvas_story(
    scenes: list[dict],
    speech_path: str,
    total_dur: float,
    output_video_path: str,
    work_dir: str,
    width: int = 1080,
    height: int = 1920,
    fps: int = 30,
) -> tuple[str, list[float], str | None]:
    """
    Render a multi-scene 2.5D character story video via headless Chromium -> FFmpeg pipe.

    Returns:
        (silent_video_path, sfx_cues_with_types, cover_frame_jpg_path)
    """
    from playwright.sync_api import sync_playwright

    template_path = Path(BASE_DIR) / "templates" / "motion_engine.html"
    if not template_path.exists():
        raise FileNotFoundError(f"Motion engine template missing: {template_path}")

    os.makedirs(work_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(output_video_path)), exist_ok=True)

    energy_env = _extract_voice_envelope(speech_path, total_dur, sample_hz=20)
    total_dur = max(4.0, float(total_dur))
    num_frames = max(1, int(round(total_dur * fps)))

    # Calculate scene transition cues for audio SFX alignment
    scene_count = max(1, len(scenes))
    each_dur = total_dur / scene_count
    sfx_cues = [round(idx * each_dur, 2) for idx in range(1, scene_count)]

    image_assets = _build_canvas_image_assets(scenes)
    payload = {
        "width": width,
        "height": height,
        "duration": total_dur,
        "transitionDur": min(0.42, each_dur * 0.32),
        "energyEnvelope": energy_env,
        "imageAssets": image_assets,
        "scenes": scenes,
    }

    cover_path = os.path.join(work_dir, "canvas_cover.jpg")
    file_url = "file:///" + quote(str(template_path.resolve()).replace("\\", "/"), safe=":/") + "?headless=1"
    exec_path = _resolve_browser_executable()

    logger.info(
        f"Rendering 2.5D Canvas story: {scene_count} scenes, {total_dur:.1f}s @ {fps}fps "
        f"({num_frames} frames, browser={'managed' if not exec_path else os.path.basename(exec_path)})"
    )

    ffmpeg_cmd = [
        FFMPEG, "-y", "-v", "error",
        "-f", "image2pipe",
        "-vcodec", "mjpeg",
        "-framerate", str(fps),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        "-r", str(fps),
        output_video_path,
    ]
    ff_log_path = os.path.join(work_dir, "ffmpeg_canvas.log")

    with sync_playwright() as p:
        launch_kwargs = {
            "headless": True,
            "args": ["--no-sandbox", "--disable-dev-shm-usage"],
        }
        if exec_path:
            launch_kwargs["executable_path"] = exec_path

        browser = p.chromium.launch(**launch_kwargs)
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto(file_url, wait_until="load")
        page.evaluate("(st) => window.setTimelineState(st)", payload)

        page.locator("#stage").wait_for(state="visible", timeout=10000)
        cover_frame_idx = min(int(fps * 1.2), num_frames - 1)
        with open(ff_log_path, "wb") as ff_log:
            ff_proc = subprocess.Popen(
                ffmpeg_cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.DEVNULL,
                stderr=ff_log,
            )
            try:
                for f_idx in range(num_frames):
                    t_sec = f_idx / fps
                    data_url = page.evaluate(
                        "(t) => { window.renderFrameAt(t); return document.getElementById('stage').toDataURL('image/jpeg', 0.92); }",
                        t_sec,
                    )
                    jpg_bytes = base64.b64decode(data_url.split(",", 1)[1])
                    if f_idx == cover_frame_idx:
                        with open(cover_path, "wb") as cf:
                            cf.write(jpg_bytes)
                    ff_proc.stdin.write(jpg_bytes)
                    if (f_idx + 1) % 300 == 0:
                        logger.info(f"  2.5D Canvas progress: {f_idx + 1}/{num_frames} frames")
                ff_proc.stdin.close()
                rc = ff_proc.wait(timeout=120)
                if rc != 0:
                    err_txt = ""
                    if os.path.exists(ff_log_path):
                        with open(ff_log_path, "r", encoding="utf-8", errors="replace") as ef:
                            err_txt = ef.read()[-400:]
                    raise RuntimeError(f"FFmpeg pipe failed (rc={rc}): {err_txt}")
            finally:
                if ff_proc.poll() is None:
                    ff_proc.kill()
                browser.close()

    if not os.path.exists(cover_path):
        cover_path = None
    logger.info(f"✓ Rendered 2.5D Canvas track ({num_frames} frames) -> {output_video_path}")
    return output_video_path, sfx_cues, cover_path

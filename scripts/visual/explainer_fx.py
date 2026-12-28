"""
explainer_fx.py - Lightweight Animated Infographic & Scroll-Stopper Overlay Engine

Generates crisp transparent animated overlay strips (8fps RGBA sprites) inside the
988x1060 media card — delivering visual motion, mechanical arrows, pulsing target
reticles, step-progress coins, and an opening 2.6s curiosity hook banner without
heavy browser/SwiftShader overhead.
"""

import math
import os
import subprocess
from PIL import Image, ImageDraw

from config import FFMPEG
from engine import get_font
from logger import get_logger

logger = get_logger("explainer_fx")

CARD_W = 988
CARD_H = 1060


def _wrap_te_lines(draw: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    words = text.strip().split()
    lines = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if draw.textlength(cand, font=font) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines[:2]


def _draw_static_hud_elements(
    d: ImageDraw.ImageDraw,
    card_meta: dict,
    active_step: int,
    total_steps: int,
) -> None:
    """Draw bottom card gradient, top-left pill badge, step coins, and gold headline."""
    grad_start = CARD_H - 270
    for y in range(grad_start, CARD_H):
        p = (y - grad_start) / 270.0
        alpha = int(225 * (p ** 1.15))
        d.line([(0, y), (CARD_W, y)], fill=(6, 8, 14, alpha))

    tag = str(card_meta.get("tag", "EXPLAINER ARCHIVE")).upper()
    font_tag = get_font(21, text=tag)
    tw = d.textlength(tag, font=font_tag)
    pw = int(tw + 56)
    d.rounded_rectangle([24, 24, 24 + pw, 66], radius=14, fill=(10, 12, 20, 225), outline=(90, 100, 125, 195), width=2)
    d.ellipse([38, 38, 52, 52], fill=(239, 68, 68, 255))
    d.text((62, 34), tag, fill=(240, 242, 248, 255), font=font_tag)

    # Top-right Step-Tracker Coins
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

    # Gold Telugu Beat Headline + English sub-caption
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


def build_animated_card_overlay_frames(
    card_meta: dict,
    out_dir: str,
    scene_idx: int,
    dur: float,
    active_step: int,
    total_steps: int,
    hook_text: str | None = None,
    fps: int = 8,
) -> tuple[str, int]:
    """
    Generate an 8fps transparent RGBA PNG sequence (`ov_{idx}_%03d.png`) for a scene:
    - Animated directional flow/chevron arrows toward the mechanical callout
    - Pulsing spotlight reticle over the subject center-right
    - Smooth animated 0.0-2.6s opening Curiosity Hook Pill on Scene 0 (massive 0-3s retention hook!)
    """
    os.makedirs(out_dir, exist_ok=True)
    n_frames = max(8, int(round(dur * fps)))

    # Base static layer rendered ONCE per scene
    base = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    d_base = ImageDraw.Draw(base, "RGBA")
    _draw_static_hud_elements(d_base, card_meta, active_step, total_steps)

    callout = str(card_meta.get("callout", "")).strip().upper()
    arrow_dir = str(card_meta.get("arrow", "right")).lower()  # up, down, right, cycle

    # Target reticle coordinate varies gently by scene so visual focus moves cleanly
    reticle_pts = [(560, 420), (480, 460), (610, 390), (430, 440)]
    rx, ry = reticle_pts[scene_idx % len(reticle_pts)]

    for f in range(n_frames):
        t = f / fps
        frame = base.copy()
        d = ImageDraw.Draw(frame, "RGBA")

        # 1. Subtle pulsing spotlight target ring + leader line to callout
        pulse = math.sin(t * 5.0)
        r_outer = int(48 + pulse * 7)
        d.ellipse([rx - r_outer, ry - r_outer, rx + r_outer, ry + r_outer], outline=(56, 189, 248, 175), width=3)
        d.ellipse([rx - 10, ry - 10, rx + 10, ry + 10], fill=(250, 204, 21, 215))

        # 2. Animated flow chevrons (>>> or ^^^ or vvv) showing active mechanical direction
        for c in range(3):
            phase = ((t * 2.6 + c * 0.33) % 1.0)
            alpha_c = int(220 * (1.0 - abs(phase - 0.5) * 1.6))
            alpha_c = max(40, min(230, alpha_c))
            if arrow_dir == "up":
                ay = int(ry + 55 - phase * 110)
                d.line([(rx + 64, ay + 14), (rx + 78, ay), (rx + 92, ay + 14)], fill=(250, 204, 21, alpha_c), width=5)
            elif arrow_dir == "down":
                ay = int(ry - 55 + phase * 110)
                d.line([(rx + 64, ay - 14), (rx + 78, ay), (rx + 92, ay - 14)], fill=(56, 189, 248, alpha_c), width=5)
            else:
                ax = int(rx + 62 + phase * 86)
                d.line([(ax - 12, ry - 14), (ax, ry), (ax - 12, ry + 14)], fill=(250, 204, 21, alpha_c), width=5)

        # 3. Pulsing Callout Metric Pill
        if callout:
            font_cal = get_font(22, text=callout)
            cw = d.textlength(callout, font=font_cal)
            bw = int(cw + 48)
            bx0 = CARD_W - 30 - bw
            by0 = CARD_H - 198
            glow_a = int(210 + 40 * pulse)
            d.rounded_rectangle([bx0, by0, bx0 + bw, by0 + 46], radius=12, fill=(12, 18, 32, 240), outline=(56, 189, 248, glow_a), width=3)
            d.ellipse([bx0 + 13, by0 + 17, bx0 + 23, by0 + 27], fill=(250, 204, 21, 255))
            d.text((bx0 + 32, by0 + 10), callout, fill=(240, 249, 255, 255), font=font_cal)

        # 4. Opening 2.6s Scroll-Stopper Telugu Hook Pill on Scene 0 (holds viewers before swipe!)
        if scene_idx == 0 and hook_text and t < 2.8:
            fade = 1.0 if t < 2.3 else max(0.0, (2.8 - t) / 0.5)
            font_hk = get_font(34, text=hook_text)
            lines = _wrap_te_lines(d, hook_text, font_hk, CARD_W - 120)
            if lines:
                lh = int(font_hk.size * 1.38)
                box_h = len(lines) * lh + 32
                max_lw = max(d.textlength(ln, font=font_hk) for ln in lines)
                box_w = min(CARD_W - 60, int(max_lw + 64))
                bx = (CARD_W - box_w) // 2
                by = 98
                bg_a = int(228 * fade)
                bd_a = int(245 * fade)
                tx_a = int(255 * fade)
                d.rounded_rectangle([bx, by, bx + box_w, by + box_h], radius=18, fill=(10, 14, 26, bg_a), outline=(250, 204, 21, bd_a), width=3)
                for li, ln in enumerate(lines):
                    lw = d.textlength(ln, font=font_hk)
                    col = (250, 204, 21, tx_a) if li == 0 else (255, 255, 255, tx_a)
                    d.text(((CARD_W - lw) / 2, by + 14 + li * lh), ln, fill=col, font=font_hk)

        frame.save(os.path.join(out_dir, f"ov_{scene_idx:02d}_{f:03d}.png"), "PNG")

    pattern = os.path.join(out_dir, f"ov_{scene_idx:02d}_%03d.png")
    return pattern, fps

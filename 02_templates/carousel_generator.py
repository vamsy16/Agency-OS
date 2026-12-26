#!/usr/bin/env python3
"""
Carousel Generator for Autonomous Agency OS.

Reads a JSON file of slides and renders clean, modern 1080x1350 PNG carousel images.
Uses Pillow only. No external fonts required.

Usage:
    python 02_templates/carousel_generator.py --sample
    python 02_templates/carousel_generator.py --input path/to/slides.json --output path/to/output_dir

JSON format (top-level object):
{
  "carousel_name": "my_carousel",
  "slides": [
    {
      "title": "Slide title",
      "subtitle": "Optional subtitle",
      "bullets": ["Point 1", "Point 2"],
      "slide_number": 1,
      "total_slides": 5,
      "brand_colors": {
        "primary": "#0F766E",
        "secondary": "#134E4A",
        "accent": "#F59E0B",
        "text": "#1F2937",
        "background": "#F8FAFC"
      },
      "handle": "@yourhandle"
    }
  ]
}

A top-level list of slide objects is also accepted.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import textwrap
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "Pillow is required. Install it with: pip install -r 02_templates/requirements.txt"
    ) from exc


WIDTH = 1080
HEIGHT = 1350
MARGIN = 90
CONTENT_WIDTH = WIDTH - (MARGIN * 2)
DEFAULT_COLORS = {
    "primary": "#0F766E",
    "secondary": "#134E4A",
    "accent": "#F59E0B",
    "text": "#1F2937",
    "background": "#F8FAFC",
}


def hex_to_rgb(value: str, fallback: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Convert #RRGGBB or #RGB to an RGB tuple."""
    if not isinstance(value, str):
        return fallback
    value = value.strip()
    if not value.startswith("#"):
        value = "#" + value
    if re.fullmatch(r"#([0-9a-fA-F]{6})", value):
        return tuple(int(value[i : i + 2], 16) for i in (1, 3, 5))
    if re.fullmatch(r"#([0-9a-fA-F]{3})", value):
        return tuple(int(ch * 2, 16) for ch in value[1:])
    return fallback


def normalize_colors(raw: Any) -> Dict[str, Tuple[int, int, int]]:
    colors: Dict[str, Tuple[int, int, int]] = {}
    raw = raw if isinstance(raw, dict) else {}
    for key, hex_default in DEFAULT_COLORS.items():
        fallback = hex_to_rgb(hex_default, (0, 0, 0))
        colors[key] = hex_to_rgb(raw.get(key, hex_default), fallback)
    return colors


def blend(
    fg: Tuple[int, int, int], bg: Tuple[int, int, int], alpha: float
) -> Tuple[int, int, int]:
    alpha = max(0.0, min(1.0, alpha))
    return tuple(int((fg[i] * alpha) + (bg[i] * (1 - alpha))) for i in range(3))


def load_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    """Load a system font if available, otherwise Pillow default."""
    candidates = []
    if bold:
        candidates.extend(
            [
                "C:/Windows/Fonts/arialbd.ttf",
                "C:/Windows/Fonts/segoeuib.ttf",
                "C:/Windows/Fonts/calibrib.ttf",
                "C:/Windows/Fonts/DejaVuSans-Bold.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                "/Library/Fonts/Arial Bold.ttf",
            ]
        )
    else:
        candidates.extend(
            [
                "C:/Windows/Fonts/arial.ttf",
                "C:/Windows/Fonts/segoeui.ttf",
                "C:/Windows/Fonts/calibri.ttf",
                "C:/Windows/Fonts/DejaVuSans.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                "/System/Library/Fonts/Supplemental/Arial.ttf",
                "/Library/Fonts/Arial.ttf",
            ]
        )
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    # Fallback: default bitmap font (fixed size). Works without external fonts.
    return ImageFont.load_default()


def text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont) -> Tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.ImageFont,
    max_width: int,
) -> List[str]:
    """Wrap text to fit max_width pixels. Handles long words."""
    text = (text or "").strip()
    if not text:
        return []
    # First pass: word-based wrap using a rough char estimate, then refine.
    avg_char = max(text_size(draw, "A", font)[0], 1)
    approx_chars = max(10, int(max_width / avg_char))
    lines: List[str] = []
    for paragraph in text.splitlines() or [""]:
        paragraph = paragraph.strip()
        if not paragraph:
            lines.append("")
            continue
        wrapped = textwrap.wrap(paragraph, width=approx_chars, break_long_words=False)
        for line in wrapped:
            # Refine: if still too wide, shrink by words/chars.
            while line and text_size(draw, line, font)[0] > max_width:
                # Try dropping last word
                parts = line.rsplit(" ", 1)
                if len(parts) == 2 and parts[0].strip():
                    remainder = parts[1]
                    line = parts[0]
                    # push remainder to next wrapped segment by reprocessing
                    # easiest: hard-break the remainder into lines
                    # but keep simple: just char-break this line
                    if text_size(draw, line, font)[0] <= max_width:
                        lines.append(line)
                        line = remainder
                        continue
                # Hard break by characters
                cut = len(line) - 1
                while cut > 1 and text_size(draw, line[:cut], font)[0] > max_width:
                    cut -= 1
                lines.append(line[:cut])
                line = line[cut:].lstrip()
            if line:
                lines.append(line)
    return lines if lines else [""]


def draw_wrapped_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    x: int,
    y: int,
    font: ImageFont.ImageFont,
    fill: Tuple[int, int, int],
    max_width: int,
    line_spacing: int = 10,
) -> int:
    """Draw wrapped text and return new y position."""
    lines = wrap_text(draw, text, font, max_width)
    for line in lines:
        if line == "":
            y += text_size(draw, "A", font)[1] + line_spacing
            continue
        draw.text((x, y), line, font=font, fill=fill)
        y += text_size(draw, line, font)[1] + line_spacing
    return y


def draw_bullet_list(
    draw: ImageDraw.ImageDraw,
    bullets: List[str],
    x: int,
    y: int,
    font: ImageFont.ImageFont,
    fill: Tuple[int, int, int],
    accent: Tuple[int, int, int],
    max_width: int,
    line_spacing: int = 12,
    bullet_spacing: int = 18,
) -> int:
    bullet_radius = 6
    bullet_indent = 34
    for item in bullets:
        item = str(item).strip()
        if not item:
            continue
        # Bullet dot
        dot_y = y + max(text_size(draw, "A", font)[1] // 2 - bullet_radius // 2, 0)
        draw.ellipse(
            (x, dot_y, x + bullet_radius * 2, dot_y + bullet_radius * 2),
            fill=accent,
        )
        text_x = x + bullet_indent
        lines = wrap_text(draw, item, font, max_width - bullet_indent)
        for i, line in enumerate(lines):
            draw.text((text_x, y), line, font=font, fill=fill)
            y += text_size(draw, line, font)[1] + line_spacing
        y += bullet_spacing
    return y


def truncate_to_width(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int
) -> str:
    text = (text or "").strip()
    if text_size(draw, text, font)[0] <= max_width:
        return text
    ellipsis = "..."
    while text and text_size(draw, text + ellipsis, font)[0] > max_width:
        text = text[:-1].rstrip()
    return (text + ellipsis) if text else ellipsis


def render_slide(slide: Dict[str, Any], output_path: Path) -> Path:
    colors = normalize_colors(slide.get("brand_colors", {}))
    primary = colors["primary"]
    secondary = colors["secondary"]
    accent = colors["accent"]
    text_color = colors["text"]
    bg = colors["background"]

    title = str(slide.get("title", "")).strip() or "Untitled Slide"
    subtitle = str(slide.get("subtitle", "")).strip()
    bullets_raw = slide.get("bullets", [])
    if isinstance(bullets_raw, str):
        bullets = [b.strip("- ").strip() for b in bullets_raw.splitlines() if b.strip()]
    elif isinstance(bullets_raw, list):
        bullets = [str(b).strip() for b in bullets_raw if str(b).strip()]
    else:
        bullets = []
    slide_number = int(slide.get("slide_number", 1) or 1)
    total_slides = int(slide.get("total_slides", 1) or 1)
    handle = str(slide.get("handle", "")).strip()
    cta = str(slide.get("cta", "")).strip()

    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    # Top accent bar
    draw.rectangle((0, 0, WIDTH, 18), fill=primary)
    # Secondary accent block (top-right)
    draw.rectangle((WIDTH - 260, 18, WIDTH, 42), fill=accent)

    # Subtle side accent bar
    draw.rectangle((0, 18, 14, HEIGHT), fill=blend(primary, bg, 0.12))

    # Bottom footer bar
    footer_top = HEIGHT - 110
    draw.rectangle((0, footer_top, WIDTH, HEIGHT), fill=secondary)
    draw.rectangle((0, footer_top, WIDTH, footer_top + 6), fill=accent)

    # Fonts
    title_font = load_font(72, bold=True)
    subtitle_font = load_font(36, bold=False)
    body_font = load_font(34, bold=False)
    small_font = load_font(26, bold=False)
    footer_font = load_font(28, bold=True)
    number_font = load_font(30, bold=True)

    # Slide number pill
    num_text = f"{slide_number}/{total_slides}"
    num_w, num_h = text_size(draw, num_text, number_font)
    pill_pad_x, pill_pad_y = 22, 12
    pill_w = num_w + pill_pad_x * 2
    pill_h = num_h + pill_pad_y * 2
    pill_x = WIDTH - MARGIN - pill_w
    pill_y = 60
    draw.rounded_rectangle(
        (pill_x, pill_y, pill_x + pill_w, pill_y + pill_h),
        radius=pill_h // 2,
        fill=primary,
    )
    draw.text((pill_x + pill_pad_x, pill_y + pill_pad_y - 1), num_text, font=number_font, fill=(255, 255, 255))

    # Handle / brand label
    if handle:
        draw.text((MARGIN, 72), handle, font=small_font, fill=blend(secondary, bg, 0.75))

    # Accent divider line
    y = 150
    draw.rectangle((MARGIN, y, MARGIN + 140, y + 8), fill=accent)
    y += 45

    # Title
    y = draw_wrapped_text(
        draw,
        title,
        MARGIN,
        y,
        title_font,
        primary,
        CONTENT_WIDTH,
        line_spacing=14,
    )
    y += 10

    # Subtitle
    if subtitle:
        y = draw_wrapped_text(
            draw,
            subtitle,
            MARGIN,
            y,
            subtitle_font,
            blend(text_color, bg, 0.85),
            CONTENT_WIDTH,
            line_spacing=10,
        )
        y += 20

    # Content card area
    card_top = y + 10
    card_bottom = footer_top - 60
    card_left = MARGIN
    card_right = WIDTH - MARGIN
    # Soft card background
    draw.rounded_rectangle(
        (card_left, card_top, card_right, card_bottom),
        radius=28,
        fill=blend(primary, bg, 0.04),
        outline=blend(primary, bg, 0.12),
        width=2,
    )
    # Inner accent line
    draw.rounded_rectangle(
        (card_left + 24, card_top + 24, card_left + 32, card_bottom - 24),
        radius=4,
        fill=accent,
    )

    # Bullets / body
    body_x = card_left + 60
    body_y = card_top + 40
    body_max_width = card_right - body_x - 40
    if bullets:
        body_y = draw_bullet_list(
            draw,
            bullets,
            body_x,
            body_y,
            body_font,
            text_color,
            accent,
            body_max_width,
            line_spacing=10,
            bullet_spacing=20,
        )
    else:
        body_y = draw_wrapped_text(
            draw,
            "Add bullet points in the slide JSON to populate this area.",
            body_x,
            body_y,
            body_font,
            blend(text_color, bg, 0.6),
            body_max_width,
        )

    # CTA near bottom of card (optional)
    if cta:
        cta_y = card_bottom - 70
        if cta_y > body_y + 10:
            cta_text = truncate_to_width(draw, cta, subtitle_font, body_max_width - 20)
            draw.text((body_x, cta_y), cta_text, font=subtitle_font, fill=primary)

    # Footer
    footer_text_left = handle or "Autonomous Agency OS"
    footer_text_left = truncate_to_width(draw, footer_text_left, footer_font, 700)
    draw.text((MARGIN, footer_top + 38), footer_text_left, font=footer_font, fill=(255, 255, 255))

    footer_right = "Swipe for more >" if slide_number < total_slides else "Book a free audit"
    footer_right = truncate_to_width(draw, footer_right, small_font, 320)
    fr_w, _ = text_size(draw, footer_right, small_font)
    draw.text((WIDTH - MARGIN - fr_w, footer_top + 42), footer_right, font=small_font, fill=(230, 240, 255))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path, format="PNG", optimize=True)
    return output_path


def load_slides(input_path: Path) -> Tuple[List[Dict[str, Any]], str]:
    with input_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    carousel_name = "carousel"
    if isinstance(data, list):
        slides = data
    elif isinstance(data, dict):
        slides = data.get("slides", [])
        carousel_name = str(data.get("carousel_name") or input_path.stem or "carousel")
    else:
        raise ValueError("JSON must be a list of slides or an object with a 'slides' list.")

    if not isinstance(slides, list) or not slides:
        raise ValueError("No slides found in JSON.")

    normalized: List[Dict[str, Any]] = []
    total = len(slides)
    for i, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict):
            raise ValueError(f"Slide {i} is not an object.")
        slide = dict(slide)
        slide.setdefault("slide_number", i)
        slide.setdefault("total_slides", total)
        slide.setdefault("brand_colors", DEFAULT_COLORS)
        slide.setdefault("handle", "@autonomousagencyos")
        normalized.append(slide)
    return normalized, slugify(carousel_name)


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    value = value.strip("_")
    return value or "carousel"


def sample_payload() -> Dict[str, Any]:
    return {
        "carousel_name": "sample_agency_carousel",
        "slides": [
            {
                "title": "Is Your Local Business Losing Leads Every Day?",
                "subtitle": "3 silent leaks that cost service businesses real revenue.",
                "bullets": [
                    "Slow mobile website with no clear booking CTA",
                    "No local SEO signals for \"near me\" searches",
                    "No retargeting to bring back interested visitors",
                ],
                "slide_number": 1,
                "total_slides": 5,
                "brand_colors": DEFAULT_COLORS,
                "handle": "@autonomousagencyos",
                "cta": "Swipe to see the fix",
            },
            {
                "title": "Leak #1: Your Website Doesn't Convert",
                "subtitle": "Traffic is useless if visitors don't take action.",
                "bullets": [
                    "Add one clear CTA above the fold",
                    "Show services, proof, and FAQs in one flow",
                    "Make booking/call/WhatsApp easy on mobile",
                ],
                "slide_number": 2,
                "total_slides": 5,
                "brand_colors": DEFAULT_COLORS,
                "handle": "@autonomousagencyos",
            },
            {
                "title": "Leak #2: You're Invisible on Local Search",
                "subtitle": "Customers search. Competitors show up. You don't.",
                "bullets": [
                    "Optimize Google Business Profile and service pages",
                    "Target local intent keywords with clear meta tags",
                    "Add schema markup so Google understands your business",
                ],
                "slide_number": 3,
                "total_slides": 5,
                "brand_colors": DEFAULT_COLORS,
                "handle": "@autonomousagencyos",
            },
            {
                "title": "Leak #3: No Follow-Up System",
                "subtitle": "Most leads need more than one touchpoint.",
                "bullets": [
                    "Use Meta/Google ads to capture high-intent demand",
                    "Retarget visitors who didn't book the first time",
                    "Track leads so you know what's actually working",
                ],
                "slide_number": 4,
                "total_slides": 5,
                "brand_colors": DEFAULT_COLORS,
                "handle": "@autonomousagencyos",
            },
            {
                "title": "Get a Simple 30-Day Growth Plan",
                "subtitle": "SEO + Ads + Content + Web, built as one system.",
                "bullets": [
                    "Find the biggest revenue leaks first",
                    "Launch quick-win fixes in week one",
                    "Track leads and scale what works",
                ],
                "slide_number": 5,
                "total_slides": 5,
                "brand_colors": DEFAULT_COLORS,
                "handle": "@autonomousagencyos",
                "cta": "DM 'AUDIT' to get started",
            },
        ],
    }


def render_slides(slides: List[Dict[str, Any]], output_dir: Path, carousel_name: str) -> List[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs: List[Path] = []
    for slide in slides:
        num = int(slide.get("slide_number", len(outputs) + 1) or (len(outputs) + 1))
        filename = f"carousel_{slugify(carousel_name)}_slide_{num:02d}.png"
        out_path = output_dir / filename
        render_slide(slide, out_path)
        outputs.append(out_path)
        print(f"Created: {out_path}")
    return outputs


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate 1080x1350 carousel PNG slides from JSON.")
    parser.add_argument("--input", "-i", help="Path to carousel JSON file.")
    parser.add_argument(
        "--output",
        "-o",
        help="Output directory for generated PNGs. Default: ./output next to JSON, or ./02_templates/sample_output for --sample.",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Generate 5 sample slides without needing an input JSON file.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)

    if args.sample:
        payload = sample_payload()
        slides = payload["slides"]
        carousel_name = payload["carousel_name"]
        output_dir = Path(args.output) if args.output else Path(__file__).resolve().parent / "sample_output"
        render_slides(slides, output_dir, carousel_name)
        print(f"Sample carousel generated ({len(slides)} slides) in: {output_dir}")
        return 0

    if not args.input:
        print("Error: provide --input <slides.json> or use --sample.", file=sys.stderr)
        return 2

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: input file not found: {input_path}", file=sys.stderr)
        return 2

    try:
        slides, carousel_name = load_slides(input_path)
    except Exception as exc:
        print(f"Error loading slides: {exc}", file=sys.stderr)
        return 2

    output_dir = Path(args.output) if args.output else input_path.parent
    render_slides(slides, output_dir, carousel_name)
    print(f"Carousel generated ({len(slides)} slides) in: {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

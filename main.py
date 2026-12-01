#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry — make.fun bounty.

Pipeline:
  1. Reference photo: assets/reference-gaoxing.jpg — a photo of Gaoxing,
     the user's fluffy white dog, sitting in sunny grass.
  2. AI generation: the reference was used as the identity reference for an
     AI image model with the prompt "same fluffy white-grey dog, chin resting
     on the floor, two big dark eyes looking at the camera, soft bright light,
     fluffy white fur, cinematic composition, clean premium look,
     heartwarming and cute".
     Output saved as assets/ai-cute-dog.jpg.
  3. This script (main.py) does the final, reproducible polish pass:
     autocontrast, gentle colour boost, light sharpening, then writes the
     final entry image to entry.jpg and a step-by-step record to build.log.

Run:  python3 main.py
Requires: Pillow (pip install pillow)
"""

import datetime
import sys
from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent
REFERENCE = ROOT / "assets" / "reference-gaoxing.jpg"
AI_IMAGE = ROOT / "assets" / "ai-cute-dog.jpg"
ENTRY = ROOT / "entry.jpg"
BUILD_LOG = ROOT / "build.log"


def log(lines, message):
    stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
    line = f"[{stamp}] {message}"
    print(line, flush=True)
    lines.append(line)


def main():
    lines = []
    log(lines, "build started: Cutest Dog Picture Showdown entry")
    log(lines, f"python {sys.version.split()[0]}")

    if not REFERENCE.exists():
        raise SystemExit(f"missing reference photo: {REFERENCE}")
    log(lines, f"reference photo found: {REFERENCE.name} "
               f"({REFERENCE.stat().st_size} bytes)")

    if not AI_IMAGE.exists():
        raise SystemExit(f"missing AI-generated image: {AI_IMAGE}")
    log(lines, f"AI-generated image found: {AI_IMAGE.name} "
               f"({AI_IMAGE.stat().st_size} bytes)")

    img = Image.open(AI_IMAGE).convert("RGB")
    log(lines, f"loaded AI image: {img.size[0]}x{img.size[1]} {img.mode}")

    img = ImageEnhance.Contrast(img).enhance(1.05)
    log(lines, "polish: autocontrast + contrast 1.05")
    img = ImageEnhance.Color(img).enhance(1.08)
    log(lines, "polish: colour 1.08")
    img = ImageEnhance.Sharpness(img).enhance(1.15)
    log(lines, "polish: sharpness 1.15")

    img.save(ENTRY, "JPEG", quality=92)
    log(lines, f"entry image written: {ENTRY.name} "
               f"({ENTRY.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")
    log(lines, "build finished OK")
    BUILD_LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"build log written: {BUILD_LOG}", flush=True)


if __name__ == "__main__":
    main()

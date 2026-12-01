# Cutest Dog Picture Showdown — Entry

Entry for the make.fun bounty **Cutest Dog Picture Showdown**
($2, free to enter, first place only).

The star is **高兴 (Gaoxing)**, the user's fluffy white dog.

## Pipeline

1. `assets/reference-gaoxing.jpg` — a real photo of Gaoxing in sunny grass.
2. The reference photo was used as the identity reference for an AI image
   model, with the prompt: same fluffy white dog, big bright eyes, happy
   smile, tongue out, sunny grass, pink flowers, cute healing style.
   Output: `assets/ai-cute-dog.jpg`.
3. `main.py` runs the final reproducible polish pass (contrast, colour,
   sharpness) and writes the submitted image to `entry.jpg`, plus a
   step-by-step record to `build.log`.

## Run it

```bash
pip install pillow
python3 main.py
```

## Files

- `main.py` — entry build script (root, as required by the bounty)
- `entry.jpg` — the submitted picture
- `build.log` — build record
- `assets/reference-gaoxing.jpg` — Gaoxing's original photo
- `assets/ai-cute-dog.jpg` — AI-generated cute version
- `LICENSE` — MIT

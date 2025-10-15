# AP Calculus AB Animations (Manim)

This repository is a growing collection of short, focused animations built with Manim to clarify key ideas in AP Calculus AB. Each folder is a self‑contained scene (source code, local config, and generated media) so concepts can be explained visually and reused in study notes or lessons.

## Purpose
- Present AP Calculus AB topics through precise, minimal visual stories
- Emphasize conceptual understanding (limits, derivatives, integrals, etc.) over algebraic manipulation
- Keep each scene self‑contained and easy to render/share

## What’s inside
- `left-limit-composition_gf_at_2minus/`: A scene about composition limits near a jump. It shows that when \(f(x)\to 2^-\), the composition follows the left‑hand limit of \(g\) at 2, so \(g(f(x))\to g(2^-)=1\).
- Each scene directory contains:
  - `scene.py`: Manim code for the animation
  - `manim.cfg`: local rendering settings (resolution, frame rate, output dir)
  - `requirements.txt`: scene dependencies
  - `media/`: generated videos/images/TeX caches

## How to use
- Open a scene directory and follow its local `README.md` (if present) for details and commands.
- Rendered videos are saved under that scene’s `media/` folder.

## Adding new scenes
- Create a new directory with a descriptive, file‑safe name (e.g., `derivative-tangent-slope_at-a`).
- Add a `scene.py` Manim class and (optionally) a short `README.md` describing the concept and intended learning outcome.
- Keep visuals simple and purposeful: highlight the idea, not the algebra.

Acknowledgments: built with Manim.

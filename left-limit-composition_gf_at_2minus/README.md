# Teaching Animation: Composition Limits with Manim

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If installation fails or you're outside the venv, check:
```bash
python3 -V         # should be 3.10–3.13
which python3
which pip          # should point inside .venv
```

macOS may require ffmpeg for video writing:
```bash
brew install ffmpeg
```

## Render
- Quick preview (low quality, faster):
```bash
manim -pql scene.py LimitCompositionScene
```
- High quality:
```bash
manim -pqh scene.py LimitCompositionScene
```

This renders an animation (in English) that shows:
- f(x) approaching 2 from below near x=0 (never reaching 2)
- g(x) with a jump at x=2: left limit 1, right limit 2
- Mapping f(x) to g via a rotating overlay and a moving vertical line at x=f(x)
- Blue intersection marking g(f(x)) following the left-hand limit at 2

## The mathematical idea (why g(f(x)) uses the left limit)
We study a composition limit in a discontinuous context. Let a be the point where we take the limit for f, and let L be the resulting y-value: f(x) → L as x → a. Suppose g has a jump at x = L, with one-sided limits
- left-hand limit: lim_{x→L−} g(x) = g(L−)
- right-hand limit: lim_{x→L+} g(x) = g(L+)

If, as x → a, the values of f(x) approach L from ONLY ONE SIDE (and stay on that side in a neighborhood), then the composition follows the corresponding one-sided limit of g at L:
- If f(x) → L from below (f(x) < L near a), then lim_{x→a} g(f(x)) = g(L−)
- If f(x) → L from above (f(x) > L near a), then lim_{x→a} g(f(x)) = g(L+)

In this project:
- f(x) → 2 from below as x → 0 (f(x) < 2 near 0)
- g jumps at x = 2 with g(2−) = 1 and g(2+) = 2
- Therefore: g(f(x)) → g(2−) = 1 as x → 0

This is a standard composition-limit principle for one-sided approach: the side from which f(x) approaches L picks the corresponding one-sided limit of g at L.

## How the animation encodes the idea
- Step 1 (focus on f): On the left, a red point moves along f near x = 0. A red horizontal line shows the current y = f(x), rising towards 2 but never reaching it. This encodes "f(x) → 2−".
- Step 2 (map f to g): We rotate a copy of f so that its y-values become x-values on the right plot. The red horizontal line becomes a red vertical line at x = f(x) on g. An orange point marks the intersection with the rotated f, and a blue point marks the value g(f(x)). Because f(x) < 2, the vertical line always stays to the left of the barrier x = 2.
- Step 3 (one-sided limit): The dashed barrier at x = 2 and the shaded region x < 2 emphasize that only the left branch of g matters for g(f(x)). Hence the blue point follows g(2−), not g(2+).

## When this reasoning can fail
- f crosses L: If f(x) oscillates around or crosses L arbitrarily close to a, the values of f(x) do not stay on one side, so a single one-sided limit of g cannot be chosen; the composition limit may fail to exist.
- No one-sided limit of g: If g lacks the relevant one-sided limit at L (e.g., wild oscillation or essential discontinuity), then g(f(x)) may not have a limit even if f(x) approaches L from one side.
- Domain issues: If f(x) approaches values where g is not defined, composition may be undefined or require a domain restriction.

## Naming suggestions (file-safe)
- left-limit-composition_gf_at_2minus
- composition-at-jump_gf_2minus
- gf-left-limit_at-2minus
- left-hand-composition-limit

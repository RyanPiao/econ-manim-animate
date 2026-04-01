---
name: manim-animate
description: Create economics animations with Manim (3Blue1Brown-style). Supply/demand, IS-LM, welfare analysis, game theory, growth models, comparative statics, and more for Econ 5200/3916. Activate for /manim-scene, /manim-graph, /manim-transform, /manim-render, /manim-template, /manim-setup.
---

# Economics Animations with Manim

Stack: Python (manim/manimce, numpy, scipy), LaTeX (MathTex).

Routes:
- `/manim-scene [description]` → Read `scene.md`. Create a Manim scene from a natural-language description of an economic concept.
- `/manim-graph [type]` → Read `graph.md`. Create coordinate-system-based economic graph animations (supply/demand, IS-LM, indifference curves, PPF, etc.).
- `/manim-transform [description]` → Read `transform.md`. Animate comparative statics: curve shifts, policy changes, parameter sweeps.
- `/manim-render [scene]` → Read `render.md`. Render scenes to MP4/GIF with quality presets.
- `/manim-template [name]` → Read `template.md`. Generate from pre-built economics templates with customization.
- `/manim-setup` → Read `setup.md`. Install Manim CE, verify dependencies (ffmpeg, LaTeX, Cairo), configure environment.

All code saves to `./animations/[project]/scenes/`. Rendered output to `./animations/[project]/media/`.

## Design Principles

1. **Every animation tells an economic story** — not just draws a graph. Build up complexity step by step.
2. **Progressive disclosure** — show axes first, then curves, then equilibrium, then the shock/policy change.
3. **LaTeX equations accompany visual changes** — when a curve shifts, show the equation change too.
4. **Consistent color coding** (from shared design system):
   - Supply: `#ef4444` (red)
   - Demand: `#3b82f6` (blue)
   - Equilibrium: `#10b981` (green)
   - Shift/new curves: `#f97316` (orange)
   - Policy instruments: `#8b5cf6` (purple)
   - Deadweight loss: `#6b7280` (gray)
   - Consumer surplus: `#93c5fd` (light blue)
   - Producer surplus: `#fca5a5` (light red)
5. **Voice-over pacing** — `self.wait(0.5)` between related animations, `self.wait(1-2)` between conceptual steps, `self.wait(3)` for key takeaways.
6. **All templates import from `base_econ_scene.py`** for shared helpers and consistent styling.

## Quick Start

```python
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE
from manim import *

class MyScene(EconScene):
    def construct(self):
        axes, labels = self.create_axes("Q", "P")
        self.play(Create(axes), *[Write(l) for l in labels])

        demand = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE)
        supply = axes.plot(lambda q: 1 + q, x_range=[0, 10], color=SUPPLY_RED)
        self.play(Create(supply), Create(demand))

        self.mark_equilibrium(axes, 4.5, 5.5)
        self.wait(2)
```

Render: `manim render -ql my_scene.py MyScene`

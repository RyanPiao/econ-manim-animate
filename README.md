# Econ Manim Animate

**3Blue1Brown-style economics animations for Econ 5200/3916** using [Manim Community Edition](https://www.manim.community/).

A Claude Code skill + template library for creating professional animated economics visualizations — supply/demand, IS-LM, welfare analysis, game theory, growth models, and more.

---

## Quick Start

### 1. Clone the Repo & Install

```bash
# Clone
git clone https://github.com/RyanPiao/econ-manim-animate.git
cd econ-manim-animate

# System dependencies (macOS)
brew install py3cairo ffmpeg pango pkg-config

# Create a Python virtual environment (required on modern macOS)
python3 -m venv .venv
source .venv/bin/activate

# Install Manim
pip install manim
```

### 2. Run Your First Animation

No LaTeX needed for this step — the `quickstart_nolatex.py` example uses plain text:

```bash
cd examples
manim render -ql -p quickstart_nolatex.py SupplyDemandQuickstart
```

The `-p` flag auto-opens the video when done. Output lands in `examples/media/videos/`.

### 3. (Optional) Install LaTeX for Math Typesetting

The full templates use `MathTex` for proper equations like $Q_d = 10 - P$. To enable this:

```bash
brew install --cask basictex
eval "$(/usr/libexec/path_helper)"
sudo tlmgr update --self
sudo tlmgr install standalone preview doublestroke relsize fundus-calligra \
  wasysym physics dvisvgm rsfs wasy jknapltx cm-super babel-english gnu-freefont
```

Then run the full LaTeX version:

```bash
manim render -ql -p quickstart.py SupplyDemandQuickstart
```

---

## What's Inside

```
econ-manim-animate/
├── README.md                    # You are here
├── SKILL.md                     # Claude Code skill definition
├── examples/
│   ├── quickstart_nolatex.py    # ⭐ Start here — no LaTeX needed
│   └── quickstart.py            # Full version with LaTeX math equations
├── templates/                   # 14 ready-to-use economics scenes
│   ├── base_econ_scene.py       # Base class with shared colors & helpers
│   ├── supply_demand.py         # Basic supply and demand
│   ├── supply_demand_shift.py   # Demand shift + comparative statics
│   ├── consumer_surplus.py      # CS/PS shaded areas
│   ├── tax_wedge.py             # Per-unit tax + deadweight loss
│   ├── indifference_curves.py   # IC family + budget constraint
│   ├── ppf.py                   # Production possibility frontier
│   ├── edgeworth_box.py         # Exchange economy
│   ├── is_lm.py                 # IS-LM model
│   ├── solow_growth.py          # Solow steady-state dynamics
│   ├── phase_diagram.py         # Generic phase diagram
│   ├── game_theory_matrix.py    # Payoff matrix + Nash equilibrium
│   ├── cobb_douglas_3d.py       # 3D production/utility surface
│   └── auction_mechanism.py     # Auction visualization
├── references/                  # Manim API quick-reference docs
├── scripts/                     # Render helper scripts
├── graph.md                     # Route: economics graph animations
├── scene.md                     # Route: create scenes from scratch
├── transform.md                 # Route: comparative statics
├── template.md                  # Route: template catalog
├── render.md                    # Route: rendering & export
└── setup.md                     # Route: installation guide
```

---

## Using the Templates

### Step 1: Copy a template to your project

```bash
# From the repo root (econ-manim-animate/)
mkdir -p my_animations/scenes
cp templates/base_econ_scene.py my_animations/scenes/
cp templates/supply_demand.py my_animations/scenes/
```

### Step 2: Customize it

Edit the scene file — change intercepts, slopes, labels, colors:

```python
# Change demand from P = 10 - Q to P = 15 - 2Q
demand = axes.plot(
    lambda q: 15 - 2 * q,    # ← your function
    x_range=[0, 7.5],
    color=DEMAND_BLUE,
    stroke_width=3,
)
```

### Step 3: Render

```bash
cd my_animations/scenes
manim render -ql supply_demand.py SupplyDemand       # 480p preview
manim render -qh supply_demand.py SupplyDemand       # 1080p lecture quality
manim render -qh --format gif supply_demand.py SupplyDemand  # GIF for slides
```

---

## Template Gallery

| Template | Topic | What It Shows |
|----------|-------|---------------|
| `supply_demand.py` | Micro | Linear S/D curves, equilibrium point, P*/Q* labels |
| `supply_demand_shift.py` | Micro | Demand shift right, before/after equilibrium, comparative statics arrows |
| `consumer_surplus.py` | Welfare | CS/PS triangles shaded, total surplus calculation |
| `tax_wedge.py` | Welfare | Per-unit tax, tax revenue, new CS/PS, deadweight loss triangle |
| `indifference_curves.py` | Consumer | Cobb-Douglas ICs, budget constraint, optimal bundle at tangency |
| `ppf.py` | Micro | Concave PPF, efficient/inefficient/infeasible points, opportunity cost |
| `edgeworth_box.py` | Exchange | Two consumers, endowment, ICs, contract curve, Pareto improvement |
| `is_lm.py` | Macro | IS-LM equilibrium, fiscal expansion shift, crowding out |
| `solow_growth.py` | Growth | sf(k) vs (n+d)k, steady state, convergence dynamics |
| `phase_diagram.py` | Dynamics | Nullclines, direction arrows, saddle path, steady state |
| `game_theory_matrix.py` | Game Theory | 2x2 payoff matrix, best responses, Nash equilibrium highlight |
| `cobb_douglas_3d.py` | Production | 3D surface with camera rotation, isoquant projections |
| `auction_mechanism.py` | Mechanism Design | Bidder valuations, first-price vs second-price comparison |

---

## Render Quality Presets

| Flag | Resolution | Use Case |
|------|-----------|----------|
| `-ql` | 480p 15fps | Quick preview while developing |
| `-qm` | 720p 30fps | Draft for review |
| `-qh` | 1080p 60fps | Lecture presentations |
| `-qk` | 4K 60fps | Final/archival quality |

Add `-p` to auto-open after rendering: `manim render -ql -p file.py Scene`

---

## Color System

All templates use a consistent color scheme matching the course design system:

| Color | Hex | Use |
|-------|-----|-----|
| 🔴 Supply Red | `#ef4444` | Supply curves |
| 🔵 Demand Blue | `#3b82f6` | Demand curves |
| 🟢 Equilibrium Green | `#10b981` | Equilibrium points, dashed lines |
| 🟠 Shift Orange | `#f97316` | Shifted curves, new equilibrium |
| 🟣 Policy Purple | `#8b5cf6` | Policy instruments |
| ⚫ DWL Gray | `#6b7280` | Deadweight loss |
| 🩵 CS Light Blue | `#93c5fd` | Consumer surplus shading |
| 🩷 PS Light Red | `#fca5a5` | Producer surplus shading |

---

## Using with Claude Code

This repo doubles as a Claude Code skill. To use it:

1. The skill is already installed at `~/.claude/skills/manim-animate/`
2. Ask Claude: *"Create a supply and demand animation showing a tax"*
3. Or use route commands in your prompt:
   - *"Use /manim-graph to create an IS-LM diagram"*
   - *"Use /manim-template tax_wedge to generate a tax animation"*
   - *"Use /manim-transform to show a supply shift from an input price increase"*

Claude reads the route docs and reference files to generate accurate Manim code.

---

## Creating Your Own Scene

```python
from manim import *
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN

config.background_color = WHITE


class MyEconScene(EconScene):
    def construct(self):
        # 1. Create axes
        axes, labels = self.create_axes("Q", "P")
        self.play(Create(axes), *[FadeIn(l) for l in labels])

        # 2. Plot curves
        demand = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE)
        supply = axes.plot(lambda q: 2 + q, x_range=[0, 10], color=SUPPLY_RED)
        self.play(Create(demand), Create(supply))

        # 3. Mark equilibrium
        eq = self.mark_equilibrium(axes, 4, 6)
        self.play(Create(eq))
        self.wait(2)
```

---

## Embedding in Slides

### Reveal.js
```html
<video data-autoplay loop muted>
  <source src="media/supply_demand.mp4" type="video/mp4">
</video>
```

### PowerPoint / Keynote
Insert the MP4 or GIF directly into your slide.

### GIF Export
```bash
manim render -qm --format gif file.py SceneName
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `pip install manim` fails with PEP 668 | Use a virtual environment: `python3 -m venv .venv && source .venv/bin/activate && pip install manim` |
| `latex` not found / `FileNotFoundError: 'latex'` | Install LaTeX: `brew install --cask basictex` then run the `tlmgr install` commands from Step 3. Or use `quickstart_nolatex.py` which skips LaTeX. |
| `cairo` not found | `brew reinstall py3cairo` then `pip install --force-reinstall manim` |
| LaTeX package errors | `sudo tlmgr install <missing-package>` from the error message |
| ffmpeg codec error | `brew upgrade ffmpeg` |
| `dvisvgm` not found | `sudo tlmgr install dvisvgm` and ensure `/Library/TeX/texbin` is in your PATH |
| White background not working | Add `config.background_color = WHITE` at top of file |

---

## License

MIT

# Conventions

## File Naming
- Scene files: `scene_[topic]_[variant].py` (e.g., `scene_supply_demand_tax.py`)
- Class names: PascalCase matching concept (e.g., `SupplyDemandTax`)

## Project Structure
```
./animations/[project-name]/
  scenes/           # Python scene files
  media/            # Manim output (auto-generated)
  manim.cfg         # Project config
```

## Scene Structure
Every `construct()` method uses section comments:
```python
def construct(self):
    # --- SETUP ---
    axes, labels = self.create_axes("Q", "P")

    # --- INITIAL STATE ---
    # Draw curves, mark equilibrium

    # --- ANIMATION ---
    # The economic story (shifts, policy, dynamics)

    # --- CONCLUSION ---
    # Key takeaway text, final wait
```

## Docstring Header
```python
class SupplyDemandTax(EconScene):
    """Supply and demand with per-unit tax.

    Course: Econ 5200/3916
    Topic: Tax incidence and deadweight loss
    Date: 2026-04-01
    """
```

## Pacing
- `self.wait(0.5)` — between related animations (e.g., curve + label)
- `self.wait(1)` — between conceptual steps
- `self.wait(2-3)` — key takeaways, final frames

## Colors
Always use constants from `base_econ_scene.py`, never raw hex strings:
```python
from base_econ_scene import SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN
```

## LaTeX
- All math uses `MathTex(r"...")`, never raw `Text()` for equations
- Variable labels use `MathTex` (e.g., `MathTex("Q^*")`)
- Descriptive labels use `Tex` (e.g., `Tex("Deadweight Loss")`)

## Background
Default to white background for lecture slides compatibility:
```python
config.background_color = WHITE
```
Or set in `manim.cfg`.

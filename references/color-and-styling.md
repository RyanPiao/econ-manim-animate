# Color and Styling — Design System Integration

## Design System Colors

Source: `/Users/openclaw/.claude/skills/shared/design-system.md`

### Primary Palette

```python
# Define at top of every scene file
SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"
SHIFT_ORANGE = "#f97316"
POLICY_PURPLE = "#8b5cf6"
DWL_GRAY = "#6b7280"
TEXT_COLOR = "#1a1a1a"
```

### Surplus / Area Colors

```python
CS_LIGHT_BLUE = "#93c5fd"    # consumer surplus fill
PS_LIGHT_RED = "#fca5a5"     # producer surplus fill
DWL_FILL = "#d1d5db"         # deadweight loss fill (lighter gray)
TAX_REVENUE_FILL = "#c4b5fd" # tax revenue fill (light purple)
```

### Usage Map

| Concept | Color | Hex |
|---------|-------|-----|
| Supply curve | Red | #ef4444 |
| Demand curve | Blue | #3b82f6 |
| Equilibrium point/lines | Green | #10b981 |
| Shifted curve | Orange | #f97316 |
| Policy intervention | Purple | #8b5cf6 |
| Deadweight loss | Gray | #6b7280 |
| Consumer surplus area | Light blue | #93c5fd |
| Producer surplus area | Light red | #fca5a5 |
| IS curve | Blue | #3b82f6 |
| LM curve | Red | #ef4444 |
| AD curve | Blue | #3b82f6 |
| AS curve | Red | #ef4444 |
| Investment / savings | Green | #10b981 |
| Depreciation | Red | #ef4444 |
| Axes and text | Dark | #1a1a1a |

## Using Colors in Manim

### Hex Strings (preferred)

```python
curve = axes.plot(lambda q: 8 - q, color="#3b82f6")
dot = Dot(point, color="#10b981")
text = Text("Supply", color="#ef4444")
```

### ManimColor Objects

```python
from manim import ManimColor

supply_color = ManimColor("#ef4444")
curve.set_color(supply_color)
```

Manim built-in constants (RED, BLUE, etc.) do NOT match the design system. Always use hex strings.

## Stroke and Fill Properties

### set_color() — Sets Both Stroke and Fill

```python
mob.set_color("#ef4444")
```

### set_stroke() — Stroke Only

```python
mob.set_stroke(color="#ef4444", width=3, opacity=1)
```

### set_fill() — Fill Only

```python
mob.set_fill(color="#93c5fd", opacity=0.3)
```

### Combined

```python
area = Polygon(*vertices)
area.set_fill(color="#93c5fd", opacity=0.3)
area.set_stroke(width=0)  # no border on surplus areas
```

## Stroke Width Conventions

| Element | stroke_width |
|---------|-------------|
| Curves (S, D, IS, LM) | 3 |
| Dashed equilibrium lines | 2 |
| Axes | 1.5 |
| Shift arrows | 2.5 |
| Area borders | 0 (no stroke on fills) |
| Thin reference lines | 1 |
| Emphasized curve | 4 |

```python
demand = axes.plot(..., color="#3b82f6")
demand.set_stroke(width=3)

dashed = DashedLine(..., color="#10b981")
dashed.set_stroke(width=2)

axes = Axes(..., axis_config={"stroke_width": 1.5})
```

## Fill Opacity Conventions

| Element | opacity |
|---------|---------|
| Consumer surplus | 0.3 |
| Producer surplus | 0.3 |
| Deadweight loss | 0.4 |
| Tax revenue | 0.3 |
| Highlighted region | 0.5 |
| Background reference | 0.15 |

## DashedLine and DashedVMobject

```python
# DashedLine for straight dashed lines
h_dash = DashedLine(
    start=axes.c2p(0, p_eq),
    end=axes.c2p(q_eq, p_eq),
    color="#10b981",
    stroke_width=2,
    dash_length=0.1,
    dashed_ratio=0.5,  # ratio of dash to gap
)

# DashedVMobject for making any VMobject dashed
dashed_curve = DashedVMobject(
    original_curve,
    num_dashes=30,
    dashed_ratio=0.5,
)
```

### Before/After States with Dashed Original

```python
# Show original curve as dashed after shift
original_dashed = DashedVMobject(demand.copy(), num_dashes=20)
original_dashed.set_stroke(opacity=0.4)

new_demand = axes.plot(lambda q: 10 - 0.8*q, color="#3b82f6")

self.play(
    Transform(demand, new_demand),
    FadeIn(original_dashed),
)
```

## White Background Setup

For lecture slides projected on white backgrounds:

```python
class EconScene(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        # All text must be dark
        # All curves use design system colors (already high-contrast on white)
```

**Critical:** With white background, never use WHITE or light colors for text/labels. Always use `"#1a1a1a"` for text.

## Color Manipulation

```python
from manim import interpolate_color, ManimColor

# Interpolate between two colors
mid = interpolate_color(ManimColor("#ef4444"), ManimColor("#3b82f6"), 0.5)

# Darken / lighten (use hex manipulation or set opacity)
mob.set_opacity(0.5)  # semi-transparent
```

## Z-Index for Layering

```python
# Higher z_index renders on top
background_area.set_z_index(-1)
curve.set_z_index(1)
dot.set_z_index(2)
label.set_z_index(3)

# Typical layer order:
# -1: shaded areas (surplus, DWL)
#  0: curves (default)
#  1: dashed lines
#  2: dots and points
#  3: labels and equations
```

## Complete Styled Supply/Demand Example

```python
SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"
CS_LIGHT_BLUE = "#93c5fd"
PS_LIGHT_RED = "#fca5a5"
TEXT_COLOR = "#1a1a1a"

class StyledSD(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        axes = Axes(
            x_range=[0, 10, 2], y_range=[0, 10, 2],
            x_length=6, y_length=5,
            axis_config={"color": TEXT_COLOR, "stroke_width": 1.5},
            tips=True,
        )

        demand = axes.plot(lambda q: 8 - 0.8*q, x_range=[0, 10], color=DEMAND_BLUE)
        demand.set_stroke(width=3)

        supply = axes.plot(lambda q: 1 + 0.7*q, x_range=[0, 10], color=SUPPLY_RED)
        supply.set_stroke(width=3)

        q_eq, p_eq = 4.67, 4.27
        eq_dot = Dot(axes.c2p(q_eq, p_eq), color=EQUILIBRIUM_GREEN, radius=0.08)
        eq_dot.set_z_index(2)

        h_dash = DashedLine(
            axes.c2p(0, p_eq), axes.c2p(q_eq, p_eq),
            color=EQUILIBRIUM_GREEN, stroke_width=2,
        )
        v_dash = DashedLine(
            axes.c2p(q_eq, 0), axes.c2p(q_eq, p_eq),
            color=EQUILIBRIUM_GREEN, stroke_width=2,
        )

        cs = Polygon(
            axes.c2p(0, p_eq), axes.c2p(0, 8), axes.c2p(q_eq, p_eq),
            fill_color=CS_LIGHT_BLUE, fill_opacity=0.3, stroke_width=0,
        ).set_z_index(-1)

        ps = Polygon(
            axes.c2p(0, p_eq), axes.c2p(0, 1), axes.c2p(q_eq, p_eq),
            fill_color=PS_LIGHT_RED, fill_opacity=0.3, stroke_width=0,
        ).set_z_index(-1)
```

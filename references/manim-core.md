# Manim Core API — Scene, Mobject, Animation

## Imports and Boilerplate

```python
from manim import *

class MyScene(Scene):
    def construct(self):
        # All animation code goes here
        pass
```

Render: `manim -pql scene.py MyScene` (-p preview, -ql low quality, -qh high quality)

## Scene Lifecycle

| Method | Purpose |
|--------|---------|
| `construct(self)` | Main entry point. Build all animations here. |
| `self.play(*animations, run_time=1)` | Play one or more animations simultaneously. |
| `self.wait(duration=1)` | Pause for `duration` seconds. |
| `self.add(*mobjects)` | Add mobjects to scene instantly (no animation). |
| `self.remove(*mobjects)` | Remove mobjects from scene instantly. |
| `self.clear()` | Remove all mobjects. |
| `self.next_section(name)` | Mark a section boundary (for splitting output). |

### play() Details

```python
# Single animation
self.play(Create(circle), run_time=2)

# Multiple simultaneous animations
self.play(Create(circle), FadeIn(label), run_time=1.5)

# Using .animate syntax for property changes
self.play(circle.animate.shift(RIGHT * 2).set_color(RED), run_time=1)
```

## Mobject Hierarchy

**Base:** `Mobject` > `VMobject` (vector) > specific classes

### Core Geometric Mobjects

| Class | Constructor | Notes |
|-------|------------|-------|
| `Dot` | `Dot(point=ORIGIN, radius=0.08, color=WHITE)` | Small circle |
| `Circle` | `Circle(radius=1, color=WHITE)` | |
| `Line` | `Line(start, end, color=WHITE)` | |
| `Arrow` | `Arrow(start, end, buff=0.25)` | Line with tip |
| `DashedLine` | `DashedLine(start, end, dash_length=0.1)` | For equilibrium lines |
| `Rectangle` | `Rectangle(width, height, color)` | |
| `Polygon` | `Polygon(*vertices)` | For surplus triangles |
| `Arc` | `Arc(radius, start_angle, angle)` | |
| `CurvedArrow` | `CurvedArrow(start, end)` | Shift arrows on curves |

### Text and Math

| Class | Constructor | Notes |
|-------|------------|-------|
| `Text` | `Text("string", font_size=24)` | Plain text |
| `MathTex` | `MathTex(r"E = mc^2")` | LaTeX math mode |
| `Tex` | `Tex(r"Hello \textbf{world}")` | LaTeX text mode |
| `DecimalNumber` | `DecimalNumber(0, num_decimal_places=2)` | Animatable number |
| `Integer` | `Integer(0)` | Animatable integer |

### Grouping

```python
# VGroup — ordered collection, supports .arrange()
group = VGroup(curve1, curve2, label)
group.arrange(DOWN, buff=0.5)
group.shift(LEFT * 2)

# Indexing
group[0]  # first element
group[1:]  # slice
```

## Common Mobject Methods

```python
mob.shift(direction)          # e.g., shift(RIGHT * 2 + UP * 0.5)
mob.move_to(point_or_mob)     # absolute positioning
mob.next_to(mob2, direction, buff=0.25)
mob.to_edge(UP, buff=0.5)
mob.to_corner(UL)
mob.align_to(mob2, direction)
mob.scale(factor)
mob.rotate(angle)             # radians
mob.set_color(color)
mob.set_opacity(value)        # 0-1
mob.set_z_index(value)        # layering
mob.copy()                    # deep copy
mob.get_center()              # returns np.array
mob.get_top() / .get_bottom() / .get_left() / .get_right()
mob.width / mob.height        # dimensions
```

## The .animate Syntax

Any mobject method can be animated via `.animate`:

```python
self.play(mob.animate.shift(RIGHT * 2))
self.play(mob.animate.set_color(RED).scale(1.5))
self.play(
    supply_curve.animate.shift(RIGHT * 1.5),
    run_time=2,
    rate_func=smooth
)
```

## Direction Constants

```
UP = np.array([0, 1, 0])
DOWN = np.array([0, -1, 0])
LEFT = np.array([-1, 0, 0])
RIGHT = np.array([1, 0, 0])
UL = UP + LEFT
UR = UP + RIGHT
DL = DOWN + LEFT
DR = DOWN + RIGHT
ORIGIN = np.array([0, 0, 0])
```

## Economics Scene Template

```python
from manim import *

# Design system colors
SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"

class EconScene(Scene):
    def construct(self):
        # White background for lecture slides
        self.camera.background_color = WHITE

        # Create axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[0, 10, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": "#1a1a1a", "stroke_width": 1.5},
            tips=True,
        )
        x_label = axes.get_x_axis_label("Q", direction=DOWN)
        y_label = axes.get_y_axis_label("P", direction=LEFT)
        labels = VGroup(x_label, y_label).set_color("#1a1a1a")

        self.play(Create(axes), Write(labels))
        self.wait()
```

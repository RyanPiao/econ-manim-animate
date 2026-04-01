# /manim-scene [description] -- Create a Manim Scene

## Trigger Phrases
- "create animation of [concept]", "animate [model]"
- "make a Manim scene for [topic]", "scene showing [phenomenon]"

## Workflow

1. **Clarify concept** -- What model? What parameters? What economic story?
2. **Choose base class**:
   - `EconScene` (extends `Scene`) -- 2D graphs, standard economics
   - `ThreeDScene` -- 3D utility surfaces, Cobb-Douglas production
3. **Generate scene** with `construct()` following section pattern
4. **Save** to `./animations/[project]/scenes/scene_[topic].py`
5. **Suggest render command**

---

## Scene Creation Checklist

- [ ] Docstring with course, topic, date
- [ ] Imports: `from manim import *` and `from base_econ_scene import ...`
- [ ] Color constants (never raw hex)
- [ ] `construct()` with SETUP / INITIAL STATE / ANIMATION / CONCLUSION sections
- [ ] LaTeX labels for all equations (`MathTex`)
- [ ] Descriptive labels with `Tex`
- [ ] Proper pacing: `self.wait()` between steps
- [ ] White background (set in `manim.cfg` or `config.background_color = WHITE`)

---

## Scene Template

```python
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN
from manim import *
import numpy as np

class ConceptName(EconScene):
    """One-line description of what this scene demonstrates.

    Course: Econ 5200/3916
    Topic: Specific topic name
    Date: YYYY-MM-DD
    """

    def construct(self):
        # --- SETUP ---
        # Define parameters
        # Create axes and labels
        axes, labels = self.create_axes("Q", "P")
        self.play(Create(axes), *[Write(l) for l in labels])
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Draw curves, functions, initial objects
        # Mark initial equilibrium or key points

        # --- ANIMATION ---
        # The economic story unfolds here
        # Shift curves, sweep parameters, show policy effects
        # Accompany each visual change with equation/label updates

        # --- CONCLUSION ---
        # Key takeaway text
        takeaway = Tex(
            r"Key insight goes here",
            font_size=30, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(takeaway))
        self.wait(3)
```

---

## Building Blocks

### Title Card (optional opener)

```python
title = Tex(r"\textbf{Supply and Demand}", font_size=44, color=BLACK)
subtitle = Tex("Market Equilibrium", font_size=30, color=DWL_GRAY).next_to(title, DOWN)
self.play(Write(title), FadeIn(subtitle))
self.wait(1.5)
self.play(FadeOut(title), FadeOut(subtitle))
```

### Axes with LaTeX Labels

```python
axes = Axes(
    x_range=[0, 12, 2], y_range=[0, 12, 2],
    x_length=6, y_length=5,
    axis_config={"color": BLACK, "include_numbers": True, "font_size": 24},
    tips=True,
)
x_lab = axes.get_x_axis_label(MathTex("Q"), edge=DOWN, direction=DOWN)
y_lab = axes.get_y_axis_label(MathTex("P"), edge=LEFT, direction=LEFT)
```

### Curve with Label

```python
curve = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE)
label = MathTex("D", color=DEMAND_BLUE, font_size=32).next_to(curve.get_end(), RIGHT)
self.play(Create(curve), Write(label))
```

### Equation Display

```python
eq = MathTex(r"Q_d = a - bP", font_size=32, color=BLACK).to_edge(UP)
self.play(Write(eq))
# Later, transform to a new equation:
eq_new = MathTex(r"Q_d' = (a + \Delta) - bP", font_size=32, color=SHIFT_ORANGE).to_edge(UP)
self.play(TransformMatchingTex(eq, eq_new))
```

### Side-by-Side Layout

```python
# Two graphs next to each other (goods market + money market)
axes_left = Axes(...).shift(LEFT * 3.5)
axes_right = Axes(...).shift(RIGHT * 3.5)
```

### Annotations and Arrows

```python
arrow = Arrow(
    start=axes.c2p(4, 6), end=axes.c2p(6, 6),
    color=SHIFT_ORANGE, stroke_width=3,
)
annotation = Tex("Demand increases", font_size=24, color=SHIFT_ORANGE).next_to(arrow, UP)
self.play(GrowArrow(arrow), Write(annotation))
```

---

## Complete Example: Minimum Wage

```python
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN, DWL_GRAY, POLICY_PURPLE
from manim import *
import numpy as np

class MinimumWage(EconScene):
    """Effect of a binding minimum wage on a labor market.

    Course: Econ 3916
    Topic: Price floors and labor surplus
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        axes, labels = self.create_axes(
            r"L \text{ (labor)}", r"W \text{ (wage)}",
            x_range=[0, 12, 2], y_range=[0, 12, 2],
        )
        self.play(Create(axes), *[Write(l) for l in labels])
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Labor demand (firms): W = 10 - L
        # Labor supply (workers): W = 2 + 0.5L
        demand = axes.plot(lambda l: 10 - l, x_range=[0, 10], color=DEMAND_BLUE)
        supply = axes.plot(lambda l: 2 + 0.5 * l, x_range=[0, 10], color=SUPPLY_RED)
        d_lab = MathTex("L^D", color=DEMAND_BLUE, font_size=32).next_to(demand.get_end(), RIGHT)
        s_lab = MathTex("L^S", color=SUPPLY_RED, font_size=32).next_to(supply.get_end(), RIGHT)

        self.play(Create(demand), Write(d_lab))
        self.play(Create(supply), Write(s_lab))

        # Free-market equilibrium: 10 - L = 2 + 0.5L => L* = 16/3, W* = 14/3
        l_star = 16 / 3
        w_star = 14 / 3
        eq = self.mark_equilibrium(axes, l_star, w_star)
        self.play(Create(eq))
        self.wait(1)

        # --- ANIMATION ---
        # Introduce minimum wage above equilibrium
        w_min = 7
        floor_line = DashedLine(
            axes.c2p(0, w_min), axes.c2p(11, w_min),
            color=POLICY_PURPLE, stroke_width=2,
        )
        floor_label = MathTex(
            r"W_{min} = 7", font_size=28, color=POLICY_PURPLE
        ).next_to(axes.c2p(11, w_min), RIGHT)
        self.play(Create(floor_line), Write(floor_label))
        self.wait(0.5)

        # Quantity demanded at w_min: 10 - L_d = 7 => L_d = 3
        # Quantity supplied at w_min: 2 + 0.5*L_s = 7 => L_s = 10
        l_d = 3
        l_s = 10
        surplus_arrow = DoubleArrow(
            axes.c2p(l_d, w_min), axes.c2p(l_s, w_min),
            color=DWL_GRAY, stroke_width=2, buff=0,
        )
        surplus_label = Tex("Surplus (Unemployment)", font_size=24, color=DWL_GRAY).next_to(
            surplus_arrow, UP, buff=0.15
        )
        self.play(GrowArrow(surplus_arrow), Write(surplus_label))
        self.wait(1)

        # DWL triangle
        dwl = Polygon(
            axes.c2p(l_d, w_min),
            axes.c2p(l_star, w_star),
            axes.c2p(l_d, 2 + 0.5 * l_d),
            color=DWL_GRAY, fill_opacity=0.4, stroke_width=0,
        )
        dwl_label = Tex("DWL", font_size=24, color=DWL_GRAY).move_to(dwl.get_center())
        self.play(FadeIn(dwl), Write(dwl_label))
        self.wait(1)

        # --- CONCLUSION ---
        takeaway = Tex(
            r"A binding minimum wage creates unemployment and deadweight loss.",
            font_size=28, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(takeaway))
        self.wait(3)
```

---

## 3D Scenes

For 3D utility surfaces or production functions, use `ThreeDScene`:

```python
from manim import *
import numpy as np

class CobbDouglas3D(ThreeDScene):
    """3D Cobb-Douglas production surface."""

    def construct(self):
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)

        axes = ThreeDAxes(
            x_range=[0, 5, 1], y_range=[0, 5, 1], z_range=[0, 10, 2],
            x_length=5, y_length=5, z_length=4,
        )
        x_lab = axes.get_x_axis_label(MathTex("K"))
        y_lab = axes.get_y_axis_label(MathTex("L"))
        z_lab = axes.get_z_axis_label(MathTex("Y"))

        surface = Surface(
            lambda u, v: axes.c2p(u, v, u ** 0.3 * v ** 0.7),
            u_range=[0.1, 5], v_range=[0.1, 5],
            resolution=(30, 30),
            fill_opacity=0.7,
        )
        surface.set_style(fill_color=DEMAND_BLUE)

        self.play(Create(axes), Write(x_lab), Write(y_lab), Write(z_lab))
        self.play(Create(surface), run_time=2)
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(5)
```

---

## Tips

- One scene = one economic idea. Split multi-part stories into separate scenes or use section comments.
- Progressive disclosure: show axes, then one curve, then the second, then equilibrium. Never dump everything at once.
- `run_time=` controls animation speed: 0.5 for simple fades, 1-2 for curve creation, 2-3 for complex transforms.
- Group related objects with `VGroup()` so they can be moved/faded together.
- Use `self.play(FadeOut(*self.mobjects))` sparingly to clear the stage between major sections.

# /manim-transform [description] -- Comparative Statics & Curve Shifts

## Trigger Phrases
- "shift supply curve", "show what happens when [policy]"
- "animate tax effect", "increase demand", "comparative statics"
- "show parameter change", "policy analysis animation"

## Workflow

1. Draw initial equilibrium (curves, labels, equilibrium point)
2. Introduce shock/policy (text label + equation change)
3. Animate curve shift with `Transform` or `ReplacementTransform`
4. Mark new equilibrium
5. Show before/after (dashed old, solid new)
6. Annotate the change (arrows, delta labels)
7. Save to `./animations/[project]/scenes/scene_[topic]_shift.py`

---

## Core Pattern: Discrete Curve Shift

The standard approach for showing a one-time shift (demand increase, supply shock, etc.):

```python
from base_econ_scene import (
    EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN,
    SHIFT_ORANGE, DWL_GRAY,
)
from manim import *

class DemandShift(EconScene):
    """Demand increase with new equilibrium.

    Course: Econ 3916
    Topic: Comparative statics — demand shift
    """

    def construct(self):
        # --- SETUP ---
        axes, labels = self.create_axes("Q", "P")
        self.play(Create(axes), *[Write(l) for l in labels])

        # --- INITIAL STATE ---
        demand_0 = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE)
        supply = axes.plot(lambda q: 1 + q, x_range=[0, 10], color=SUPPLY_RED)
        d0_label = MathTex("D_0", color=DEMAND_BLUE, font_size=32).next_to(demand_0.get_end(), RIGHT)
        s_label = MathTex("S", color=SUPPLY_RED, font_size=32).next_to(supply.get_end(), RIGHT)

        self.play(Create(supply), Write(s_label))
        self.play(Create(demand_0), Write(d0_label))

        # Initial equilibrium
        eq0 = self.mark_equilibrium(axes, 4.5, 5.5)
        self.play(Create(eq0))
        self.wait(1)

        # --- ANIMATION: Demand shifts right ---
        shock_text = Tex(
            r"Income increases $\Rightarrow$ demand shifts right",
            font_size=28, color=SHIFT_ORANGE,
        ).to_edge(UP)
        self.play(Write(shock_text))
        self.wait(0.5)

        # New demand curve (shifted right by 3)
        demand_1 = axes.plot(lambda q: 13 - q, x_range=[0, 10], color=SHIFT_ORANGE)
        d1_label = MathTex("D_1", color=SHIFT_ORANGE, font_size=32).next_to(demand_1.get_end(), RIGHT)

        # Make old curve dashed
        demand_0_dashed = demand_0.copy().set_stroke(opacity=0.4)
        d0_label_faded = d0_label.copy().set_opacity(0.4)

        self.play(
            Transform(demand_0, demand_0_dashed),
            Transform(d0_label, d0_label_faded),
        )
        self.play(Create(demand_1), Write(d1_label))

        # Shift arrow
        shift_arrow = Arrow(
            axes.c2p(5, 5), axes.c2p(8, 5),
            color=SHIFT_ORANGE, stroke_width=3,
        )
        self.play(GrowArrow(shift_arrow))
        self.wait(0.5)

        # New equilibrium
        # New: 13 - q = 1 + q => q = 6, p = 7
        eq0_faded = eq0.copy().set_opacity(0.3)
        self.play(Transform(eq0, eq0_faded))

        eq1 = self.mark_equilibrium(axes, 6, 7)
        self.play(Create(eq1))

        # Delta annotation
        delta = MathTex(
            r"\Delta Q^* = +1.5, \quad \Delta P^* = +1.5",
            font_size=26, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(delta))
        self.wait(2)
```

---

## ValueTracker Pattern: Continuous Parameter Changes

Use `ValueTracker` + `always_redraw` when you want to smoothly sweep a parameter (e.g., gradually increase a tax rate):

```python
class ContinuousTaxSweep(EconScene):
    """Smooth animation of increasing tax wedge."""

    def construct(self):
        axes, labels = self.create_axes("Q", "P")
        self.play(Create(axes), *[Write(l) for l in labels])

        # Fixed curves
        supply = axes.plot(lambda q: 1 + q, x_range=[0, 10], color=SUPPLY_RED)
        demand = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE)
        self.play(Create(supply), Create(demand))

        # Tax parameter (starts at 0)
        tax = ValueTracker(0)

        # Dynamic supply curve that shifts with tax
        supply_tax = always_redraw(
            lambda: axes.plot(
                lambda q: 1 + q + tax.get_value(),
                x_range=[0, max(0.1, 10 - tax.get_value())],
                color=SHIFT_ORANGE,
                stroke_width=3,
            )
        )

        # Dynamic equilibrium dot
        eq_dot = always_redraw(lambda: Dot(
            axes.c2p(
                (10 - 1 - tax.get_value()) / 2,
                (10 + 1 + tax.get_value()) / 2,
            ),
            color=EQUILIBRIUM_GREEN,
            radius=0.08,
        ))

        # Dynamic tax label
        tax_label = always_redraw(
            lambda: MathTex(
                f"t = {tax.get_value():.1f}",
                font_size=30, color=SHIFT_ORANGE,
            ).to_corner(UR)
        )

        self.play(Create(supply_tax), Create(eq_dot), Write(tax_label))

        # Smoothly increase tax from 0 to 4
        self.play(tax.animate.set_value(4), run_time=4, rate_func=smooth)
        self.wait(2)
```

### always_redraw Essentials

```python
# always_redraw takes a lambda that returns a NEW Mobject each frame.
# The old one is automatically removed and replaced.

dynamic_line = always_redraw(
    lambda: DashedLine(
        axes.c2p(0, tracker.get_value()),
        axes.c2p(10, tracker.get_value()),
        color=POLICY_PURPLE,
    )
)

# Add it once, then just animate the tracker:
self.add(dynamic_line)
self.play(tracker.animate.set_value(7), run_time=2)
```

---

## TransformMatchingTex: Equation Morphing

Animate equation changes so students see exactly what changed:

```python
# Initial equation
eq0 = MathTex(r"Q_d", r"=", r"a", r"-", r"bP").to_edge(UP)
self.play(Write(eq0))

# After shock: intercept changes from a to (a + delta)
eq1 = MathTex(r"Q_d'", r"=", r"(a + \Delta)", r"-", r"bP").to_edge(UP)
eq1[2].set_color(SHIFT_ORANGE)  # Highlight the changed part

self.play(TransformMatchingTex(eq0, eq1))
```

Key rule: each string in the `MathTex(...)` list is a separate submobject. Matching parts stay put; changed parts morph. Split your equation so the changing piece is its own string.

---

## Multi-Step Policy Analysis

For complex scenarios (e.g., fiscal + monetary policy, or sequential shocks):

```python
class FiscalMonetaryMix(EconScene):
    """IS-LM: Fiscal expansion followed by monetary accommodation."""

    def construct(self):
        axes, labels = self.create_axes("Y", "r", x_range=[0, 1200, 200], y_range=[0, 10, 2])
        self.play(Create(axes), *[Write(l) for l in labels])

        # Step 1: Initial IS-LM
        is_0 = axes.plot(lambda y: 4 - y / 250, x_range=[0, 1000], color=DEMAND_BLUE)
        lm_0 = axes.plot(lambda y: y / 200 - 1, x_range=[0, 1000], color=SUPPLY_RED)
        self.play(Create(is_0), Create(lm_0))
        eq0 = self.mark_equilibrium(axes, 556, 1.78)
        self.play(Create(eq0))
        self.wait(1)

        # Step 2: Fiscal expansion (IS shifts right)
        step1_text = Tex(r"Step 1: Government spending $\uparrow$", font_size=28, color=SHIFT_ORANGE).to_edge(UP)
        self.play(Write(step1_text))

        is_0_dashed = is_0.copy().set_stroke(opacity=0.3)
        self.play(Transform(is_0, is_0_dashed))

        is_1 = axes.plot(lambda y: 6 - y / 250, x_range=[0, 1000], color=SHIFT_ORANGE)
        is_1_label = MathTex("IS'", color=SHIFT_ORANGE, font_size=28).next_to(is_1.get_end(), DOWN)
        self.play(Create(is_1), Write(is_1_label))

        eq1 = self.mark_equilibrium(axes, 700, 2.5)
        self.play(Create(eq1))
        self.wait(1.5)

        # Step 3: Monetary accommodation (LM shifts right)
        step2_text = Tex(r"Step 2: Central bank accommodates", font_size=28, color=POLICY_PURPLE).to_edge(UP)
        self.play(ReplacementTransform(step1_text, step2_text))

        lm_0_dashed = lm_0.copy().set_stroke(opacity=0.3)
        self.play(Transform(lm_0, lm_0_dashed))

        lm_1 = axes.plot(lambda y: y / 200 - 2.5, x_range=[0, 1000], color=POLICY_PURPLE)
        lm_1_label = MathTex("LM'", color=POLICY_PURPLE, font_size=28).next_to(lm_1.get_end(), UP)
        self.play(Create(lm_1), Write(lm_1_label))

        eq1_faded = eq1.copy().set_opacity(0.3)
        self.play(Transform(eq1, eq1_faded))
        eq2 = self.mark_equilibrium(axes, 850, 1.75)
        self.play(Create(eq2))
        self.wait(2)
```

---

## Common Shift Patterns

### Supply Shift (Cost Shock)

```python
# Supply shifts up by cost increase c
supply_new = axes.plot(lambda q: (q - a_s) / b_s + c, x_range=[0, 10], color=SHIFT_ORANGE)
```

### Tax Wedge

```python
# Per-unit tax t: supply effectively shifts up by t
tax = 3
supply_tax = axes.plot(lambda q: (q / b_s) + a_s / b_s + tax, x_range=[0, 10], color=SHIFT_ORANGE)

# Show tax wedge bracket
bracket = BraceBetweenPoints(
    axes.c2p(q_tax, p_buyer), axes.c2p(q_tax, p_seller), direction=RIGHT,
    color=POLICY_PURPLE,
)
bracket_label = MathTex(f"t = {tax}", font_size=26, color=POLICY_PURPLE).next_to(bracket, RIGHT)
```

### Subsidy (Opposite Direction)

```python
# Supply shifts down by subsidy s
supply_sub = axes.plot(lambda q: (q / b_s) + a_s / b_s - s, x_range=[0, 10], color=POLICY_PURPLE)
```

### Price Ceiling / Floor

```python
# Horizontal dashed line at regulated price
ceiling = DashedLine(
    axes.c2p(0, p_ceil), axes.c2p(11, p_ceil),
    color=POLICY_PURPLE, stroke_width=2,
)
ceiling_label = MathTex(r"\bar{P}", font_size=28, color=POLICY_PURPLE).next_to(
    axes.c2p(0, p_ceil), LEFT
)
```

---

## Before/After Styling

Standard convention for showing the transition:

| Element | Old (before) | New (after) |
|---------|-------------|-------------|
| Curve | Dashed, opacity 0.3-0.4 | Solid, full opacity |
| Label | Subscript `_0`, faded | Subscript `_1` or `'`, full color |
| Equilibrium | Faded dot + dashed lines | Bright dot + dashed lines |
| Color | Original (DEMAND_BLUE, SUPPLY_RED) | SHIFT_ORANGE for shifted curve |

```python
# Fade old, show new
old_curve_ghost = old_curve.copy().set_stroke(opacity=0.3)
self.play(Transform(old_curve, old_curve_ghost))
self.play(Create(new_curve))
```

---

## Tips

- Always show the initial equilibrium clearly before introducing any change.
- Use `self.wait(1)` after showing the shock text and before animating the shift -- let students read.
- For `always_redraw`, the lambda must create a fresh Mobject each call. Do not reference stale variables.
- `ValueTracker` + `always_redraw` is best for "what if" explorations; discrete `Transform` is best for one-shot policy analysis.
- When showing DWL after a shift, shade it last so it visually "pops" as the punchline.

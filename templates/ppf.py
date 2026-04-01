"""
Production Possibility Frontier.

Course:  [Course Name]
Topic:   PPF, opportunity cost, and efficiency
Date:    [Date]

Render:
    manim render -ql ppf.py PPF
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from manim import *
from base_econ_scene import (
    EconScene,
    SUPPLY_RED,
    DEMAND_BLUE,
    EQUILIBRIUM_GREEN,
    SHIFT_ORANGE,
    DWL_GRAY,
    ACCENT,
)

config.background_color = WHITE


class PPF(EconScene):
    """Animate a concave PPF with efficiency concepts and opportunity cost.

    PPF: y = sqrt(100 - x^2), scaled to fit axes [0, 10] x [0, 10].
    Efficient point A on the frontier, inefficient point B inside,
    infeasible point C outside.  Animate movement along the curve to
    illustrate opportunity cost.
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Production Possibility Frontier", color=BLACK, font_size=42)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- AXES ---

        axes, labels = self.create_axes(
            x_label="Good X",
            y_label="Good Y",
            x_range=[0, 12, 2],
            y_range=[0, 12, 2],
            x_length=6,
            y_length=5,
        )
        axes.shift(DOWN * 0.3)
        for lab in labels:
            lab.shift(DOWN * 0.3)

        self.play(Create(axes), FadeIn(labels[0]), FadeIn(labels[1]))
        self.wait(0.3)

        # --- PPF CURVE ---

        ppf = axes.plot(
            lambda x: np.sqrt(100 - x ** 2),
            x_range=[0, 10],
            color=ACCENT,
            stroke_width=3,
        )
        ppf_label = Tex("PPF", color=ACCENT, font_size=30).next_to(
            axes.coords_to_point(8, 7), UR, buff=0.15
        )

        self.play(Create(ppf), FadeIn(ppf_label))
        self.wait(0.5)

        # --- POINTS: EFFICIENT, INEFFICIENT, INFEASIBLE ---

        # A: efficient (on curve)
        ax, ay = 6, np.sqrt(100 - 36)  # (6, 8)
        point_a = Dot(axes.coords_to_point(ax, ay), color=EQUILIBRIUM_GREEN, radius=0.08)
        label_a = Tex("A (efficient)", color=EQUILIBRIUM_GREEN, font_size=24).next_to(
            point_a, UR, buff=0.1
        )

        # B: inefficient (inside)
        bx, by = 4, 4
        point_b = Dot(axes.coords_to_point(bx, by), color=DWL_GRAY, radius=0.08)
        label_b = Tex("B (inefficient)", color=DWL_GRAY, font_size=24).next_to(
            point_b, DR, buff=0.1
        )

        # C: infeasible (outside)
        cx, cy = 8, 8
        point_c = Dot(axes.coords_to_point(cx, cy), color=SUPPLY_RED, radius=0.08)
        label_c = Tex("C (infeasible)", color=SUPPLY_RED, font_size=24).next_to(
            point_c, UR, buff=0.1
        )

        self.play(
            FadeIn(point_a, scale=0.5), FadeIn(label_a),
            run_time=0.7,
        )
        self.play(
            FadeIn(point_b, scale=0.5), FadeIn(label_b),
            run_time=0.7,
        )
        self.play(
            FadeIn(point_c, scale=0.5), FadeIn(label_c),
            run_time=0.7,
        )
        self.wait(0.5)

        # --- OPPORTUNITY COST ---

        # Show tangent line slope at point A
        # dy/dx = -x / sqrt(100 - x^2)  at x=6 => -6/8 = -0.75
        slope = -6 / 8
        tangent_len = 2.5  # in data units along x
        t_x1 = ax - tangent_len
        t_y1 = ay - slope * (t_x1 - ax)
        t_x2 = ax + tangent_len
        t_y2 = ay - slope * (t_x2 - ax)

        tangent = Line(
            axes.coords_to_point(t_x1, t_y1),
            axes.coords_to_point(t_x2, t_y2),
            color=SHIFT_ORANGE,
            stroke_width=2,
        )

        oc_text = MathTex(
            r"\text{OC} = \left|\frac{dy}{dx}\right| = 0.75",
            color=SHIFT_ORANGE,
            font_size=26,
        ).to_corner(UR).shift(DOWN * 0.8)

        self.play(Create(tangent), FadeIn(oc_text))
        self.wait(1)

        # --- ANIMATE MOVEMENT ALONG PPF ---

        # Fade extra points/labels for clarity
        self.play(
            FadeOut(point_b), FadeOut(label_b),
            FadeOut(point_c), FadeOut(label_c),
            FadeOut(tangent), FadeOut(oc_text),
        )

        # Moving dot tracker along PPF
        t_val = ValueTracker(ax)  # start at x = 6

        moving_dot = always_redraw(
            lambda: Dot(
                axes.coords_to_point(
                    t_val.get_value(),
                    np.sqrt(max(100 - t_val.get_value() ** 2, 0)),
                ),
                color=EQUILIBRIUM_GREEN,
                radius=0.08,
            )
        )

        # Replace static dot with moving dot
        self.play(FadeOut(point_a), FadeOut(label_a))
        self.add(moving_dot)

        move_label = Tex(
            "Moving along PPF...", color=ACCENT, font_size=26
        ).to_corner(UR).shift(DOWN * 0.8)
        self.play(FadeIn(move_label))

        # Animate from x=6 to x=9 (more X, less Y)
        self.play(t_val.animate.set_value(9), run_time=2, rate_func=smooth)
        self.wait(0.3)

        # Animate back to x=3
        self.play(t_val.animate.set_value(3), run_time=2, rate_func=smooth)
        self.wait(0.3)

        # Return to A
        self.play(t_val.animate.set_value(6), run_time=1.5, rate_func=smooth)
        self.wait(1.5)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

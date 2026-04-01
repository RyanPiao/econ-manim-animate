"""
Indifference curves with budget constraint and optimal bundle.

Course:  [Course Name]
Topic:   Consumer theory — utility maximisation
Date:    [Date]

Render:
    manim render -ql indifference_curves.py IndifferenceCurves
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from manim import *
from base_econ_scene import (
    EconScene,
    DEMAND_BLUE,
    SUPPLY_RED,
    EQUILIBRIUM_GREEN,
    SHIFT_ORANGE,
    POLICY_PURPLE,
    ACCENT,
)

config.background_color = WHITE


class IndifferenceCurves(EconScene):
    """Animate indifference curves, budget constraint, and tangency optimum.

    Preferences: U(x, y) = x^{0.5} y^{0.5}  (Cobb-Douglas, equal shares)
    Indifference curves at U = 2, 3, 4.

    Budget: p_x = 1, p_y = 2, m = 12
    Budget line: x + 2y = 12  =>  y = 6 - 0.5x

    Optimal bundle: MRS = p_x / p_y => y/x = 1/2
    Combined with budget: x* = 6, y* = 3, U* = sqrt(18) ~ 4.24
    (For visual clarity we use the U=3 and U=4 curves and mark the
    optimum at the tangency of the budget line with the U ~ 4.24 curve,
    which we round to U = sqrt(18).)
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Indifference Curves and Budget Constraint", color=BLACK, font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- AXES ---

        axes, labels = self.create_axes(
            x_label="x",
            y_label="y",
            x_range=[0, 14, 2],
            y_range=[0, 10, 2],
            x_length=6.5,
            y_length=5,
        )
        axes.shift(DOWN * 0.3 + LEFT * 0.3)
        for lab in labels:
            lab.shift(DOWN * 0.3 + LEFT * 0.3)

        self.play(Create(axes), FadeIn(labels[0]), FadeIn(labels[1]))
        self.wait(0.3)

        # --- INDIFFERENCE CURVES ---

        ic_colors = [DEMAND_BLUE, POLICY_PURPLE, SHIFT_ORANGE]
        u_levels = [2, 3, 4]
        ic_curves = []

        for u_bar, col in zip(u_levels, ic_colors):
            # U = x^0.5 * y^0.5 = u_bar  =>  y = u_bar^2 / x
            u2 = u_bar ** 2
            ic = axes.plot(
                lambda x, u2=u2: u2 / x,
                x_range=[max(u2 / 9.5, 0.5), min(13.5, u2 / 0.3)],
                color=col,
                stroke_width=2.5,
            )
            ic_curves.append(ic)

        ic_labels = []
        for i, (u_bar, col) in enumerate(zip(u_levels, ic_colors)):
            u2 = u_bar ** 2
            # Place label near the right end of the curve
            lx = min(12, u2 / 0.6)
            ly = u2 / lx
            lab = MathTex(
                f"U={u_bar}", color=col, font_size=24
            ).next_to(axes.coords_to_point(lx, ly), RIGHT, buff=0.1)
            ic_labels.append(lab)

        for ic, lab in zip(ic_curves, ic_labels):
            self.play(Create(ic), FadeIn(lab), run_time=0.8)
        self.wait(0.5)

        # --- BUDGET CONSTRAINT ---
        # y = 6 - 0.5x,  x in [0, 12]

        budget = axes.plot(
            lambda x: 6 - 0.5 * x,
            x_range=[0, 12],
            color=SUPPLY_RED,
            stroke_width=3,
        )
        budget_label = Tex("BL", color=SUPPLY_RED, font_size=28).next_to(
            axes.coords_to_point(11, 0.5), RIGHT, buff=0.1
        )
        budget_eq = MathTex(
            r"x + 2y = 12", color=SUPPLY_RED, font_size=26
        ).next_to(budget_label, UP, buff=0.15)

        self.play(Create(budget), FadeIn(budget_label), FadeIn(budget_eq))
        self.wait(0.5)

        # --- OPTIMAL BUNDLE ---
        # x* = 6, y* = 3

        opt_point = axes.coords_to_point(6, 3)
        opt_dot = Dot(opt_point, color=EQUILIBRIUM_GREEN, radius=0.08)

        opt_label = MathTex(
            r"(x^*, y^*) = (6, 3)", color=EQUILIBRIUM_GREEN, font_size=26
        ).next_to(opt_dot, UR, buff=0.15)

        self.play(FadeIn(opt_dot, scale=0.5), FadeIn(opt_label))
        self.wait(0.5)

        # Draw the IC through the optimum: U = sqrt(18)
        u_star_sq = 18  # U*^2
        ic_star = axes.plot(
            lambda x: u_star_sq / x,
            x_range=[max(u_star_sq / 9.5, 0.5), min(13.5, u_star_sq / 0.3)],
            color=EQUILIBRIUM_GREEN,
            stroke_width=2.5,
            stroke_opacity=0.7,
        )
        ic_star_label = MathTex(
            r"U^* \approx 4.24", color=EQUILIBRIUM_GREEN, font_size=24
        ).next_to(axes.coords_to_point(12.5, 1.5), RIGHT, buff=0.1)

        self.play(Create(ic_star), FadeIn(ic_star_label), run_time=0.8)
        self.wait(0.5)

        # --- MRS ANNOTATION ---

        mrs_text = MathTex(
            r"\text{MRS} = \frac{y}{x} = \frac{p_x}{p_y} = \frac{1}{2}",
            color=ACCENT,
            font_size=28,
        ).to_corner(UR).shift(DOWN * 0.8)

        self.play(FadeIn(mrs_text))
        self.wait(2)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

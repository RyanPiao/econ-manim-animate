"""
Demand shift with comparative statics.

Course:  [Course Name]
Topic:   Shifts in demand — income increase
Date:    [Date]

Render:
    manim render -ql supply_demand_shift.py SupplyDemandShift
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *
from base_econ_scene import (
    EconScene,
    SUPPLY_RED,
    DEMAND_BLUE,
    EQUILIBRIUM_GREEN,
    SHIFT_ORANGE,
    ACCENT,
)

config.background_color = WHITE


class SupplyDemandShift(EconScene):
    """Animate a rightward demand shift (income increase) and new equilibrium.

    Initial demand:  P = 10 - Q
    Supply:          P = 2 + Q
    Initial eq:      Q* = 4,  P* = 6

    New demand:      P = 13 - Q   (shift right by 3)
    New eq:          Q* = 5.5, P* = 7.5
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Demand Shift: Income Increase", color=BLACK, font_size=42)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- AXES ---

        axes, labels = self.create_axes(
            x_range=[0, 12, 2],
            y_range=[0, 14, 2],
            x_length=6,
            y_length=5,
        )
        axes.shift(DOWN * 0.3)
        for lab in labels:
            lab.shift(DOWN * 0.3)

        self.play(Create(axes), FadeIn(labels[0]), FadeIn(labels[1]))
        self.wait(0.3)

        # --- INITIAL STATE ---

        supply = axes.plot(
            lambda q: 2 + q, x_range=[0, 10], color=SUPPLY_RED, stroke_width=3
        )
        supply_label = Tex("S", color=SUPPLY_RED, font_size=32).next_to(
            axes.coords_to_point(10, 12), RIGHT, buff=0.1
        )

        demand = axes.plot(
            lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE, stroke_width=3
        )
        demand_label = Tex(r"$D_1$", color=DEMAND_BLUE, font_size=32).next_to(
            axes.coords_to_point(9.5, 0.5), RIGHT, buff=0.1
        )

        self.play(
            Create(supply), FadeIn(supply_label),
            Create(demand), FadeIn(demand_label),
        )
        self.wait(0.3)

        # Initial equilibrium
        eq1_group = self.mark_equilibrium(axes, x_star=4, y_star=6)
        eq1_labels = self.projection_labels(
            axes, 4, 6, "Q^*_1", "P^*_1", color=EQUILIBRIUM_GREEN
        )
        self.play(Create(eq1_group), FadeIn(eq1_labels))
        self.wait(0.5)

        # Equation
        eq_text = MathTex(
            r"Q_d = 10 - P", color=DEMAND_BLUE, font_size=28
        ).to_corner(UR).shift(DOWN * 0.8)
        self.play(FadeIn(eq_text))
        self.wait(0.5)

        # --- DEMAND SHIFT ---

        # Make old demand dashed
        demand_old = DashedVMobject(demand.copy(), num_dashes=30)
        demand_old.set_color(DEMAND_BLUE)
        demand_old.set_stroke(opacity=0.4)

        new_demand = axes.plot(
            lambda q: 13 - q, x_range=[0, 11], color=SHIFT_ORANGE, stroke_width=3
        )
        new_demand_label = Tex(r"$D_2$", color=SHIFT_ORANGE, font_size=32).next_to(
            axes.coords_to_point(11, 2), RIGHT, buff=0.1
        )

        shift_arrow = Arrow(
            start=axes.coords_to_point(5, 5),
            end=axes.coords_to_point(8, 5),
            color=SHIFT_ORANGE,
            buff=0.1,
            stroke_width=3,
        )
        shift_text = Tex(
            r"Income $\uparrow$", color=SHIFT_ORANGE, font_size=26
        ).next_to(shift_arrow, UP, buff=0.1)

        self.play(
            FadeIn(demand_old),
            ReplacementTransform(demand, new_demand),
            ReplacementTransform(demand_label, new_demand_label),
            run_time=1.5,
        )
        self.play(GrowArrow(shift_arrow), FadeIn(shift_text))
        self.wait(0.5)

        # Update equation
        eq_text_new = MathTex(
            r"Q_d = (10 + \Delta a) - P", color=SHIFT_ORANGE, font_size=28
        ).move_to(eq_text.get_center())
        self.play(TransformMatchingTex(eq_text, eq_text_new))
        self.wait(0.5)

        # --- NEW EQUILIBRIUM ---

        # Fade old equilibrium
        self.play(eq1_group.animate.set_opacity(0.3), eq1_labels.animate.set_opacity(0.3))

        eq2_group = self.mark_equilibrium(
            axes, x_star=5.5, y_star=7.5, color=SHIFT_ORANGE
        )
        eq2_labels = self.projection_labels(
            axes, 5.5, 7.5, "Q^*_2", "P^*_2", color=SHIFT_ORANGE
        )
        self.play(Create(eq2_group), FadeIn(eq2_labels))
        self.wait(0.5)

        # --- COMPARATIVE STATICS ARROWS ---

        p_arrow = Arrow(
            start=axes.coords_to_point(-1.0, 6),
            end=axes.coords_to_point(-1.0, 7.5),
            color=ACCENT,
            buff=0.05,
            stroke_width=3,
        )
        p_annot = MathTex(r"P \uparrow", color=ACCENT, font_size=26).next_to(
            p_arrow, LEFT, buff=0.1
        )

        q_arrow = Arrow(
            start=axes.coords_to_point(4, -0.8),
            end=axes.coords_to_point(5.5, -0.8),
            color=ACCENT,
            buff=0.05,
            stroke_width=3,
        )
        q_annot = MathTex(r"Q \uparrow", color=ACCENT, font_size=26).next_to(
            q_arrow, DOWN, buff=0.1
        )

        self.play(
            GrowArrow(p_arrow), FadeIn(p_annot),
            GrowArrow(q_arrow), FadeIn(q_annot),
        )
        self.wait(2)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

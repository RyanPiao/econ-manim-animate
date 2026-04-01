"""
Basic supply and demand diagram.

Course:  [Course Name]
Topic:   Supply and demand — market equilibrium
Date:    [Date]

Render:
    manim render -ql supply_demand.py SupplyDemand
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *
from base_econ_scene import (
    EconScene,
    SUPPLY_RED,
    DEMAND_BLUE,
    EQUILIBRIUM_GREEN,
    ACCENT,
)

config.background_color = WHITE


class SupplyDemand(EconScene):
    """Animate a basic linear supply-and-demand diagram.

    Demand:  P = 10 - Q   (Qd = 10 - P)
    Supply:  P = 2 + Q    (Qs = -2 + P)
    Equilibrium: Q* = 4, P* = 6
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Supply and Demand", color=BLACK, font_size=44)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- AXES ---

        axes, labels = self.create_axes(
            x_label="Q",
            y_label="P",
            x_range=[0, 12, 2],
            y_range=[0, 12, 2],
            x_length=6,
            y_length=5,
        )
        axes.shift(DOWN * 0.3)
        for lab in labels:
            lab.shift(DOWN * 0.3)

        self.play(Create(axes), FadeIn(labels[0]), FadeIn(labels[1]))
        self.wait(0.5)

        # --- DEMAND CURVE ---

        demand = axes.plot(
            lambda q: 10 - q,
            x_range=[0, 10],
            color=DEMAND_BLUE,
            stroke_width=3,
        )
        demand_label = Tex("D", color=DEMAND_BLUE, font_size=32).next_to(
            axes.coords_to_point(9.5, 0.5), RIGHT, buff=0.1
        )

        self.play(Create(demand), FadeIn(demand_label))
        self.wait(0.5)

        # --- SUPPLY CURVE ---

        supply = axes.plot(
            lambda q: 2 + q,
            x_range=[0, 10],
            color=SUPPLY_RED,
            stroke_width=3,
        )
        supply_label = Tex("S", color=SUPPLY_RED, font_size=32).next_to(
            axes.coords_to_point(9.5, 11.5), RIGHT, buff=0.1
        )

        self.play(Create(supply), FadeIn(supply_label))
        self.wait(0.5)

        # --- EQUILIBRIUM ---

        eq_group = self.mark_equilibrium(axes, x_star=4, y_star=6)
        proj_labels = self.projection_labels(
            axes, 4, 6, "Q^*=4", "P^*=6", color=EQUILIBRIUM_GREEN
        )
        self.play(Create(eq_group), FadeIn(proj_labels))
        self.wait(0.5)

        # --- EQUATIONS ---

        eq_demand = MathTex(
            r"Q_d = 10 - P", color=DEMAND_BLUE, font_size=30
        )
        eq_supply = MathTex(
            r"Q_s = -2 + P", color=SUPPLY_RED, font_size=30
        )
        eq_equil = MathTex(
            r"Q^* = 4,\; P^* = 6",
            color=EQUILIBRIUM_GREEN,
            font_size=30,
        )

        equations = VGroup(eq_demand, eq_supply, eq_equil).arrange(
            DOWN, buff=0.25
        )
        equations.to_corner(UR).shift(DOWN * 0.8)

        for eq in equations:
            self.play(FadeIn(eq, shift=LEFT * 0.3), run_time=0.6)
        self.wait(1.5)

        # --- CLEANUP ---

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=1,
        )
        self.wait(0.3)

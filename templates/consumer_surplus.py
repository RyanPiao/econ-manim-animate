"""
Consumer and producer surplus with shaded areas.

Course:  [Course Name]
Topic:   Welfare analysis — CS, PS, and total surplus
Date:    [Date]

Render:
    manim render -ql consumer_surplus.py ConsumerSurplus
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *
from base_econ_scene import (
    EconScene,
    SUPPLY_RED,
    DEMAND_BLUE,
    EQUILIBRIUM_GREEN,
    CS_LIGHT_BLUE,
    PS_LIGHT_RED,
    ACCENT,
)

config.background_color = WHITE


class ConsumerSurplus(EconScene):
    """Animate consumer surplus and producer surplus as shaded triangles.

    Demand:  P = 10 - Q
    Supply:  P = 2 + Q
    Equilibrium: Q* = 4, P* = 6

    CS = triangle above P* below demand  = 0.5 * 4 * 4 = 8
    PS = triangle below P* above supply  = 0.5 * 4 * 4 = 8
    TS = CS + PS = 16
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Consumer and Producer Surplus", color=BLACK, font_size=42)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- AXES ---

        axes, labels = self.create_axes(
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

        # --- CURVES ---

        demand = axes.plot(
            lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE, stroke_width=3
        )
        demand_label = Tex("D", color=DEMAND_BLUE, font_size=32).next_to(
            axes.coords_to_point(9.5, 0.5), RIGHT, buff=0.1
        )

        supply = axes.plot(
            lambda q: 2 + q, x_range=[0, 10], color=SUPPLY_RED, stroke_width=3
        )
        supply_label = Tex("S", color=SUPPLY_RED, font_size=32).next_to(
            axes.coords_to_point(9.5, 11.5), RIGHT, buff=0.1
        )

        self.play(
            Create(demand), FadeIn(demand_label),
            Create(supply), FadeIn(supply_label),
        )
        self.wait(0.3)

        # --- EQUILIBRIUM ---

        eq_group = self.mark_equilibrium(axes, x_star=4, y_star=6)
        proj_labels = self.projection_labels(
            axes, 4, 6, "Q^*=4", "P^*=6", color=EQUILIBRIUM_GREEN
        )
        self.play(Create(eq_group), FadeIn(proj_labels))
        self.wait(0.5)

        # --- CONSUMER SURPLUS ---

        # CS is the area between demand and the horizontal line P = 6, from Q = 0 to Q = 4.
        # We use a Polygon for precise triangular shading.
        cs_vertices = [
            axes.coords_to_point(0, 6),   # left at P*
            axes.coords_to_point(0, 10),  # demand intercept
            axes.coords_to_point(4, 6),   # equilibrium
        ]
        cs_area = Polygon(
            *cs_vertices,
            color=CS_LIGHT_BLUE,
            fill_color=CS_LIGHT_BLUE,
            fill_opacity=0.4,
            stroke_width=0,
        )
        cs_label = Tex("CS", color=DEMAND_BLUE, font_size=28).move_to(
            axes.coords_to_point(1.3, 7.8)
        )

        self.play(FadeIn(cs_area), FadeIn(cs_label))
        self.wait(0.5)

        # --- PRODUCER SURPLUS ---

        ps_vertices = [
            axes.coords_to_point(0, 2),   # supply intercept
            axes.coords_to_point(0, 6),   # left at P*
            axes.coords_to_point(4, 6),   # equilibrium
        ]
        ps_area = Polygon(
            *ps_vertices,
            color=PS_LIGHT_RED,
            fill_color=PS_LIGHT_RED,
            fill_opacity=0.4,
            stroke_width=0,
        )
        ps_label = Tex("PS", color=SUPPLY_RED, font_size=28).move_to(
            axes.coords_to_point(1.3, 4.2)
        )

        self.play(FadeIn(ps_area), FadeIn(ps_label))
        self.wait(0.5)

        # --- TOTAL SURPLUS ---

        ts_eq = MathTex(
            r"\text{TS} = \text{CS} + \text{PS}",
            color=BLACK,
            font_size=30,
        ).to_corner(UR).shift(DOWN * 0.8)

        ts_val = MathTex(
            r"= 8 + 8 = 16",
            color=EQUILIBRIUM_GREEN,
            font_size=30,
        ).next_to(ts_eq, DOWN, buff=0.2, aligned_edge=LEFT)

        self.play(FadeIn(ts_eq))
        self.wait(0.3)
        self.play(FadeIn(ts_val))
        self.wait(2)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

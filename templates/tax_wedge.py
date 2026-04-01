"""
Per-unit tax with deadweight loss.

Course:  [Course Name]
Topic:   Tax incidence, tax revenue, and deadweight loss
Date:    [Date]

Render:
    manim render -ql tax_wedge.py TaxWedge
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from manim import *
from base_econ_scene import (
    EconScene,
    SUPPLY_RED,
    DEMAND_BLUE,
    EQUILIBRIUM_GREEN,
    POLICY_PURPLE,
    DWL_GRAY,
    CS_LIGHT_BLUE,
    PS_LIGHT_RED,
    ACCENT,
)

config.background_color = WHITE


class TaxWedge(EconScene):
    """Animate a per-unit tax, showing price wedge, revenue, and DWL.

    Demand:  P = 10 - Q
    Supply:  P = 2 + Q
    Free-market eq: Q* = 4, P* = 6

    Tax t = 3 per unit.
    Supply + tax: P = 5 + Q
    New eq: Q_t = 2.5, Pb = 7.5, Ps = 4.5
    """

    def construct(self):

        # --- TITLE ---

        title = Tex("Per-Unit Tax and Deadweight Loss", color=BLACK, font_size=42)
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

        # --- INITIAL STATE ---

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
            Create(supply), FadeIn(supply_label),
            Create(demand), FadeIn(demand_label),
        )

        # Free-market equilibrium (subtle)
        eq_dot = Dot(axes.coords_to_point(4, 6), color=EQUILIBRIUM_GREEN, radius=0.06)
        self.play(FadeIn(eq_dot))
        self.wait(0.5)

        # --- TAX: SHIFT SUPPLY UP ---

        supply_tax = axes.plot(
            lambda q: 5 + q, x_range=[0, 7], color=POLICY_PURPLE, stroke_width=3
        )
        supply_tax_label = Tex(r"$S + t$", color=POLICY_PURPLE, font_size=32).next_to(
            axes.coords_to_point(6.5, 11.5), RIGHT, buff=0.1
        )

        # Tax bracket annotation
        tax_brace = BraceBetweenPoints(
            axes.coords_to_point(10.5, 2 + 10),
            axes.coords_to_point(10.5, 5 + 7),
            direction=RIGHT,
            color=POLICY_PURPLE,
        )
        # Simpler approach: annotate on the supply curves
        tax_arrow = DoubleArrow(
            start=axes.coords_to_point(2.5, 4.5),
            end=axes.coords_to_point(2.5, 7.5),
            color=POLICY_PURPLE,
            buff=0,
            stroke_width=2.5,
            tip_length=0.15,
        )
        tax_label = MathTex(r"t = 3", color=POLICY_PURPLE, font_size=26).next_to(
            tax_arrow, LEFT, buff=0.1
        )

        self.play(Create(supply_tax), FadeIn(supply_tax_label), run_time=1)
        self.play(GrowArrow(tax_arrow), FadeIn(tax_label))
        self.wait(0.5)

        # --- NEW EQUILIBRIUM ---

        q_t = 2.5
        p_b = 7.5  # buyer price
        p_s = 4.5  # seller price

        # Dashed lines for Pb
        h_line_pb = DashedLine(
            axes.coords_to_point(0, p_b),
            axes.coords_to_point(q_t, p_b),
            color=POLICY_PURPLE,
            dash_length=0.08,
        )
        pb_label = MathTex(r"P_b", color=POLICY_PURPLE, font_size=26).next_to(
            axes.coords_to_point(0, p_b), LEFT, buff=0.1
        )

        # Dashed lines for Ps
        h_line_ps = DashedLine(
            axes.coords_to_point(0, p_s),
            axes.coords_to_point(q_t, p_s),
            color=POLICY_PURPLE,
            dash_length=0.08,
        )
        ps_label = MathTex(r"P_s", color=POLICY_PURPLE, font_size=26).next_to(
            axes.coords_to_point(0, p_s), LEFT, buff=0.1
        )

        # Vertical line at Q_t
        v_line = DashedLine(
            axes.coords_to_point(q_t, p_b),
            axes.coords_to_point(q_t, 0),
            color=POLICY_PURPLE,
            dash_length=0.08,
        )
        qt_label = MathTex(r"Q_t", color=POLICY_PURPLE, font_size=26).next_to(
            axes.coords_to_point(q_t, 0), DOWN, buff=0.1
        )

        self.play(
            Create(h_line_pb), FadeIn(pb_label),
            Create(h_line_ps), FadeIn(ps_label),
            Create(v_line), FadeIn(qt_label),
            run_time=1.2,
        )
        self.wait(0.5)

        # --- SHADED AREAS ---

        # New CS triangle: (0, Pb) -> (0, 10) -> (Qt, Pb)
        cs_area = Polygon(
            axes.coords_to_point(0, p_b),
            axes.coords_to_point(0, 10),
            axes.coords_to_point(q_t, p_b),
            fill_color=CS_LIGHT_BLUE,
            fill_opacity=0.4,
            stroke_width=0,
        )
        cs_lab = Tex("CS", color=DEMAND_BLUE, font_size=24).move_to(
            axes.coords_to_point(0.8, 9)
        )

        # New PS triangle: (0, 2) -> (0, Ps) -> (Qt, Ps)
        ps_area = Polygon(
            axes.coords_to_point(0, 2),
            axes.coords_to_point(0, p_s),
            axes.coords_to_point(q_t, p_s),
            fill_color=PS_LIGHT_RED,
            fill_opacity=0.4,
            stroke_width=0,
        )
        ps_lab = Tex("PS", color=SUPPLY_RED, font_size=24).move_to(
            axes.coords_to_point(0.8, 3.2)
        )

        # Tax revenue rectangle: (0, Ps) -> (0, Pb) -> (Qt, Pb) -> (Qt, Ps)
        rev_area = Polygon(
            axes.coords_to_point(0, p_s),
            axes.coords_to_point(0, p_b),
            axes.coords_to_point(q_t, p_b),
            axes.coords_to_point(q_t, p_s),
            fill_color=POLICY_PURPLE,
            fill_opacity=0.2,
            stroke_width=0,
        )
        rev_lab = Tex("Tax Rev.", color=POLICY_PURPLE, font_size=22).move_to(
            axes.coords_to_point(1.25, 6)
        )

        # DWL triangle: (Qt, Ps) -> (Qt, Pb) -> (4, 6)
        dwl_area = Polygon(
            axes.coords_to_point(q_t, p_s),
            axes.coords_to_point(q_t, p_b),
            axes.coords_to_point(4, 6),
            fill_color=DWL_GRAY,
            fill_opacity=0.4,
            stroke_width=0,
        )
        dwl_lab = Tex("DWL", color=DWL_GRAY, font_size=22).move_to(
            axes.coords_to_point(3.5, 6)
        )

        self.play(FadeIn(cs_area), FadeIn(cs_lab), run_time=0.6)
        self.play(FadeIn(ps_area), FadeIn(ps_lab), run_time=0.6)
        self.play(FadeIn(rev_area), FadeIn(rev_lab), run_time=0.6)
        self.play(FadeIn(dwl_area), FadeIn(dwl_lab), run_time=0.6)
        self.wait(0.5)

        # --- SUMMARY ---

        summary = VGroup(
            MathTex(r"P_b = 7.5", color=POLICY_PURPLE, font_size=26),
            MathTex(r"P_s = 4.5", color=POLICY_PURPLE, font_size=26),
            MathTex(r"Q_t = 2.5", color=POLICY_PURPLE, font_size=26),
            MathTex(r"\text{DWL} = \tfrac{1}{2}(3)(1.5) = 2.25", color=DWL_GRAY, font_size=26),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).to_corner(UR).shift(DOWN * 0.8)

        for line in summary:
            self.play(FadeIn(line, shift=LEFT * 0.3), run_time=0.5)
        self.wait(2)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

"""
Quickstart (no LaTeX required): Supply and Demand.

This version avoids ALL LaTeX calls so it runs without a TeX installation.
Great for testing your Manim setup before installing BasicTeX.

Run:
    manim render -ql quickstart_nolatex.py SupplyDemandQuickstart
    manim render -ql -p quickstart_nolatex.py SupplyDemandQuickstart  # auto-open

Once you install LaTeX (brew install --cask basictex), switch to
quickstart.py which uses proper math typesetting.
"""

from manim import *

config.background_color = WHITE

SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"
CS_LIGHT_BLUE = "#93c5fd"
PS_LIGHT_RED = "#fca5a5"


class SupplyDemandQuickstart(Scene):
    def construct(self):
        # ── STEP 1: Title ──────────────────────────────────────
        title = Text("Supply and Demand", color=BLACK, font_size=40, weight=BOLD)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # ── STEP 2: Axes (no numbers to avoid LaTeX) ──────────
        axes = Axes(
            x_range=[0, 12, 2],
            y_range=[0, 12, 2],
            x_length=6,
            y_length=5,
            axis_config={"color": BLACK, "include_numbers": False, "include_ticks": True},
            tips=True,
        )
        x_label = Text("Q", color=BLACK, font_size=28).next_to(axes.x_axis, DOWN, buff=0.3)
        y_label = Text("P", color=BLACK, font_size=28).next_to(axes.y_axis, LEFT, buff=0.3)

        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label))
        self.wait(0.5)

        # ── STEP 3: Demand curve (P = 10 - Q) ─────────────────
        demand = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE, stroke_width=3)
        d_label = Text("D", color=DEMAND_BLUE, font_size=28).next_to(
            axes.c2p(9.5, 0.5), RIGHT, buff=0.1
        )
        self.play(Create(demand), FadeIn(d_label))
        self.wait(0.5)

        # ── STEP 4: Supply curve (P = 2 + Q) ──────────────────
        supply = axes.plot(lambda q: 2 + q, x_range=[0, 10], color=SUPPLY_RED, stroke_width=3)
        s_label = Text("S", color=SUPPLY_RED, font_size=28).next_to(
            axes.c2p(9.5, 11.5), RIGHT, buff=0.1
        )
        self.play(Create(supply), FadeIn(s_label))
        self.wait(0.5)

        # ── STEP 5: Equilibrium (Q*=4, P*=6) ──────────────────
        q_star, p_star = 4, 6
        eq_point = Dot(axes.c2p(q_star, p_star), color=EQUILIBRIUM_GREEN, radius=0.08)

        h_dash = DashedLine(
            axes.c2p(0, p_star), axes.c2p(q_star, p_star),
            color=EQUILIBRIUM_GREEN, stroke_width=1.5, dash_length=0.1,
        )
        v_dash = DashedLine(
            axes.c2p(q_star, 0), axes.c2p(q_star, p_star),
            color=EQUILIBRIUM_GREEN, stroke_width=1.5, dash_length=0.1,
        )

        p_lab = Text("P*=6", font_size=18, color=EQUILIBRIUM_GREEN).next_to(
            axes.c2p(0, p_star), LEFT, buff=0.15
        )
        q_lab = Text("Q*=4", font_size=18, color=EQUILIBRIUM_GREEN).next_to(
            axes.c2p(q_star, 0), DOWN, buff=0.15
        )

        self.play(Create(eq_point), Create(h_dash), Create(v_dash))
        self.play(FadeIn(p_lab), FadeIn(q_lab))
        self.wait(1)

        # ── STEP 6: Consumer Surplus (shaded triangle) ─────────
        cs_area = Polygon(
            axes.c2p(0, p_star),
            axes.c2p(0, 10),
            axes.c2p(q_star, p_star),
            fill_color=CS_LIGHT_BLUE,
            fill_opacity=0.4,
            stroke_width=0,
        )
        cs_label = Text("CS", color=DEMAND_BLUE, font_size=22).move_to(axes.c2p(1.3, 7.8))
        self.play(FadeIn(cs_area), FadeIn(cs_label))
        self.wait(0.5)

        # ── STEP 7: Producer Surplus (shaded triangle) ─────────
        ps_area = Polygon(
            axes.c2p(0, 2),
            axes.c2p(0, p_star),
            axes.c2p(q_star, p_star),
            fill_color=PS_LIGHT_RED,
            fill_opacity=0.4,
            stroke_width=0,
        )
        ps_label = Text("PS", color=SUPPLY_RED, font_size=22).move_to(axes.c2p(1.3, 4.2))
        self.play(FadeIn(ps_area), FadeIn(ps_label))
        self.wait(0.5)

        # ── STEP 8: Equations in corner ────────────────────────
        eq_d = Text("Qd = 10 - P", color=DEMAND_BLUE, font_size=20)
        eq_s = Text("Qs = -2 + P", color=SUPPLY_RED, font_size=20)
        eq_eq = Text("Q*=4, P*=6", color=EQUILIBRIUM_GREEN, font_size=20)
        equations = VGroup(eq_d, eq_s, eq_eq).arrange(DOWN, buff=0.2)
        equations.to_corner(UR).shift(DOWN * 0.8)

        for eq in equations:
            self.play(FadeIn(eq, shift=LEFT * 0.3), run_time=0.5)
        self.wait(2)

        # ── DONE ──────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

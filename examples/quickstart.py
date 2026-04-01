"""
Quickstart: Supply and Demand in 60 lines.

This is the simplest possible economics animation. It draws:
1. Axes with Q and P labels
2. A downward-sloping demand curve (blue)
3. An upward-sloping supply curve (red)
4. The equilibrium point with dashed projection lines (green)

Run:
    manim render -ql quickstart.py SupplyDemandQuickstart

    -ql  = low quality (480p, fast — good for previewing)
    -qh  = high quality (1080p — good for lectures)
    -p   = auto-open the video when done

Output lands in:  media/videos/quickstart/480p15/SupplyDemandQuickstart.mp4
"""

from manim import *

# White background so it looks good on lecture slides
config.background_color = WHITE

# Economics color constants
SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"


class SupplyDemandQuickstart(Scene):
    def construct(self):
        # ── STEP 1: Title ──────────────────────────────────────
        title = Tex("Supply and Demand", color=BLACK, font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # ── STEP 2: Axes ──────────────────────────────────────
        axes = Axes(
            x_range=[0, 12, 2],
            y_range=[0, 12, 2],
            x_length=6,
            y_length=5,
            axis_config={"color": BLACK, "include_numbers": True, "font_size": 24},
            tips=True,
        )
        x_label = axes.get_x_axis_label(MathTex("Q", color=BLACK), edge=DOWN, direction=DOWN)
        y_label = axes.get_y_axis_label(MathTex("P", color=BLACK), edge=LEFT, direction=LEFT)

        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label))
        self.wait(0.5)

        # ── STEP 3: Demand curve (P = 10 - Q) ─────────────────
        demand = axes.plot(lambda q: 10 - q, x_range=[0, 10], color=DEMAND_BLUE, stroke_width=3)
        d_label = Tex("D", color=DEMAND_BLUE, font_size=32).next_to(
            axes.c2p(9.5, 0.5), RIGHT, buff=0.1
        )
        self.play(Create(demand), FadeIn(d_label))
        self.wait(0.5)

        # ── STEP 4: Supply curve (P = 2 + Q) ──────────────────
        supply = axes.plot(lambda q: 2 + q, x_range=[0, 10], color=SUPPLY_RED, stroke_width=3)
        s_label = Tex("S", color=SUPPLY_RED, font_size=32).next_to(
            axes.c2p(9.5, 11.5), RIGHT, buff=0.1
        )
        self.play(Create(supply), FadeIn(s_label))
        self.wait(0.5)

        # ── STEP 5: Equilibrium (Q*=4, P*=6) ──────────────────
        q_star, p_star = 4, 6
        eq_point = Dot(axes.c2p(q_star, p_star), color=EQUILIBRIUM_GREEN, radius=0.08)

        # Dashed lines from equilibrium to axes
        h_dash = DashedLine(axes.c2p(0, p_star), axes.c2p(q_star, p_star),
                            color=EQUILIBRIUM_GREEN, stroke_width=1.5, dash_length=0.1)
        v_dash = DashedLine(axes.c2p(q_star, 0), axes.c2p(q_star, p_star),
                            color=EQUILIBRIUM_GREEN, stroke_width=1.5, dash_length=0.1)

        # Labels on axes
        p_label = MathTex("P^*=6", font_size=22, color=EQUILIBRIUM_GREEN).next_to(
            axes.c2p(0, p_star), LEFT, buff=0.15
        )
        q_label = MathTex("Q^*=4", font_size=22, color=EQUILIBRIUM_GREEN).next_to(
            axes.c2p(q_star, 0), DOWN, buff=0.15
        )

        self.play(Create(eq_point), Create(h_dash), Create(v_dash))
        self.play(FadeIn(p_label), FadeIn(q_label))
        self.wait(2)

        # ── STEP 6: Equations in corner ────────────────────────
        eq_d = MathTex(r"Q_d = 10 - P", color=DEMAND_BLUE, font_size=28)
        eq_s = MathTex(r"Q_s = -2 + P", color=SUPPLY_RED, font_size=28)
        eq_eq = MathTex(r"Q^*=4,\; P^*=6", color=EQUILIBRIUM_GREEN, font_size=28)
        equations = VGroup(eq_d, eq_s, eq_eq).arrange(DOWN, buff=0.2)
        equations.to_corner(UR).shift(DOWN * 0.8)

        for eq in equations:
            self.play(FadeIn(eq, shift=LEFT * 0.3), run_time=0.5)
        self.wait(2)

        # ── DONE ──────────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

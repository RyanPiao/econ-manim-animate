"""Solow growth model steady-state dynamics.

Course: Econ 5200/3916
Topic: Solow model, capital accumulation, steady state
Date: 2026-04-01

Render: manim render -ql solow_growth.py SolowGrowth
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: solow_growth
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
S = 0.3            # Savings rate
ALPHA = 0.35       # Capital share (Cobb-Douglas exponent)
A_TFP = 2.0        # Total factor productivity
N = 0.02           # Population growth rate
DELTA = 0.05       # Depreciation rate
K_MAX = 15         # x-axis range for k (capital per worker)
Y_MAX = 4          # y-axis range
K0 = 2.0           # Starting capital (for convergence animation)
# --------------------------------


class SolowGrowth(EconScene):
    """Solow growth model: savings curve, break-even line, steady state.

    Course: Econ 5200/3916
    Topic: Solow model and convergence dynamics
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        def production(k):
            """Per-worker production: y = A * k^alpha."""
            return A_TFP * k ** ALPHA

        def savings(k):
            """Per-worker savings: s * f(k)."""
            return S * production(k)

        def breakeven(k):
            """Break-even investment: (n + delta) * k."""
            return (N + DELTA) * k

        # Steady state: s * A * k^alpha = (n+delta) * k
        # => k* = (s*A / (n+delta))^(1/(1-alpha))
        k_star = (S * A_TFP / (N + DELTA)) ** (1 / (1 - ALPHA))
        y_star = production(k_star)
        sf_star = savings(k_star)

        axes, labels = self.create_axes(
            x_label="k", y_label="y, i",
            x_range=[0, K_MAX, 2], y_range=[0, Y_MAX, 0.5],
            x_length=7, y_length=5,
        )
        self.play(Create(axes), *[Write(l) for l in labels])
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Plot sf(k) curve
        sf_curve = axes.plot(
            savings, x_range=[0.01, K_MAX - 0.5], color=DEMAND_BLUE,
        )
        sf_label = MathTex(
            r"sf(k)", font_size=28, color=DEMAND_BLUE,
        ).next_to(sf_curve.point_from_proportion(0.85), UR, buff=0.1)

        # Plot (n+delta)*k line
        be_line = axes.plot(
            breakeven, x_range=[0, K_MAX - 0.5], color=SUPPLY_RED,
        )
        be_label = MathTex(
            r"(n+\delta)k", font_size=28, color=SUPPLY_RED,
        ).next_to(be_line.get_end(), RIGHT, buff=0.1)

        self.play(Create(sf_curve), Write(sf_label))
        self.play(Create(be_line), Write(be_label))
        self.wait(0.5)

        # Mark steady state
        eq = self.mark_equilibrium(axes, k_star, sf_star)
        eq_labels = self.projection_labels(
            axes, k_star, sf_star, "k^*", "sf(k^*)", color=EQUILIBRIUM_GREEN,
        )
        ss_label = MathTex(
            r"k^*", font_size=28, color=EQUILIBRIUM_GREEN,
        ).next_to(axes.c2p(k_star, 0), DOWN, buff=0.2)

        self.play(Create(eq), Write(eq_labels))
        self.wait(1)

        # Also show y* on the production function
        prod_curve = axes.plot(
            production, x_range=[0.01, K_MAX - 0.5], color=DWL_GRAY,
            stroke_width=2, stroke_opacity=0.5,
        )
        prod_label = MathTex(
            r"f(k)", font_size=28, color=DWL_GRAY,
        ).next_to(prod_curve.point_from_proportion(0.9), UR, buff=0.1)
        self.play(Create(prod_curve), Write(prod_label))

        y_star_dash = DashedLine(
            axes.c2p(k_star, 0), axes.c2p(k_star, y_star),
            color=EQUILIBRIUM_GREEN, stroke_width=1, dash_length=0.08,
        )
        y_star_dot = Dot(axes.c2p(k_star, y_star), color=EQUILIBRIUM_GREEN, radius=0.06)
        y_star_label = MathTex(
            r"y^*", font_size=24, color=EQUILIBRIUM_GREEN,
        ).next_to(axes.c2p(0, y_star), LEFT, buff=0.15)
        y_star_hdash = DashedLine(
            axes.c2p(0, y_star), axes.c2p(k_star, y_star),
            color=EQUILIBRIUM_GREEN, stroke_width=1, dash_length=0.08,
        )
        self.play(
            Create(y_star_dash), Create(y_star_hdash),
            FadeIn(y_star_dot), Write(y_star_label),
        )
        self.wait(1)

        # --- ANIMATION ---
        # Convergence from k0 < k*
        # Show the gap between sf(k) and (n+delta)*k as capital accumulation
        k_current = K0
        num_steps = 8
        convergence_arrows = VGroup()
        gap_braces = VGroup()

        # Starting position marker
        k_dot = Dot(
            axes.c2p(k_current, savings(k_current)),
            color=SHIFT_ORANGE, radius=0.07,
        )
        k_label = MathTex(
            r"k_0", font_size=24, color=SHIFT_ORANGE,
        ).next_to(axes.c2p(k_current, 0), DOWN, buff=0.15)
        self.play(FadeIn(k_dot), Write(k_label))
        self.wait(0.5)

        # Show gap at k0
        gap_top = axes.c2p(k_current, savings(k_current))
        gap_bot = axes.c2p(k_current, breakeven(k_current))
        gap_brace = BraceBetweenPoints(
            gap_top, gap_bot, direction=RIGHT, color=SHIFT_ORANGE,
        )
        gap_text = MathTex(
            r"\Delta k > 0", font_size=22, color=SHIFT_ORANGE,
        ).next_to(gap_brace, RIGHT, buff=0.1)
        self.play(Create(gap_brace), Write(gap_text))
        self.wait(1)

        # Animate convergence steps
        self.play(FadeOut(gap_brace), FadeOut(gap_text))

        for i in range(num_steps):
            k_next = k_current + 0.4 * (savings(k_current) - breakeven(k_current))
            if abs(k_next - k_star) < 0.1:
                k_next = k_star
            k_next = min(k_next, k_star)

            arrow = Arrow(
                axes.c2p(k_current, 0.05),
                axes.c2p(k_next, 0.05),
                color=SHIFT_ORANGE, stroke_width=2.5,
                max_tip_length_to_length_ratio=0.2,
                buff=0,
            )
            convergence_arrows.add(arrow)
            self.play(GrowArrow(arrow), run_time=0.4)

            # Move the dot
            new_dot_pos = axes.c2p(k_next, savings(k_next))
            self.play(k_dot.animate.move_to(new_dot_pos), run_time=0.3)

            k_current = k_next
            if abs(k_current - k_star) < 0.15:
                break

        self.wait(0.5)

        # Label at steady state
        ss_text = Tex(
            "Steady state", font_size=24, color=EQUILIBRIUM_GREEN,
        ).next_to(axes.c2p(k_star, sf_star), UR, buff=0.2)
        self.play(Write(ss_text))
        self.wait(1)

        # --- CONCLUSION ---
        # Steady-state condition
        ss_eq = MathTex(
            r"sf(k^*) = (n + \delta) k^*",
            font_size=30, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(ss_eq))
        self.wait(3)

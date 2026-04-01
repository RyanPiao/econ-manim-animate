"""IS-LM model with fiscal expansion and crowding out.

Course: Econ 5200/3916
Topic: IS-LM equilibrium, fiscal policy, crowding out
Date: 2026-04-01

Render: manim render -ql is_lm.py ISLM
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: is_lm
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
# IS curve: r = A/b - (1/(b * multiplier)) * Y
A = 8             # Autonomous spending
C_MPC = 0.6       # Marginal propensity to consume
B_INV = 1.5       # Investment sensitivity to interest rate
DELTA_G = 3       # Fiscal expansion (increase in G)

# LM curve: r = (k/h) * Y - M/(P*h)
M_OVER_P = 6      # Real money supply
K_MONEY = 0.5     # Income sensitivity of money demand
H_MONEY = 1.0     # Interest-rate sensitivity of money demand

Y_MAX = 14
R_MAX = 10
# --------------------------------


class ISLM(EconScene):
    """IS-LM model: fiscal expansion shifts IS right, raising Y and r.

    Course: Econ 5200/3916
    Topic: IS-LM equilibrium and crowding out
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        multiplier = 1 / (1 - C_MPC)

        def is_curve(y):
            """IS: r = A/b - Y / (b * multiplier)."""
            return A / B_INV - y / (B_INV * multiplier)

        def is_curve_shifted(y):
            """IS' after fiscal expansion."""
            return (A + DELTA_G) / B_INV - y / (B_INV * multiplier)

        def lm_curve(y):
            """LM: r = (k/h)*Y - M/(P*h)."""
            return (K_MONEY / H_MONEY) * y - M_OVER_P / H_MONEY

        axes, labels = self.create_axes(
            x_label="Y", y_label="r",
            x_range=[0, Y_MAX, 2], y_range=[0, R_MAX, 2],
        )
        self.play(Create(axes), *[Write(l) for l in labels])
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Find valid x-ranges where curves are positive
        is_x_max = min(Y_MAX, A * multiplier)  # where IS hits r=0
        lm_x_min = M_OVER_P / K_MONEY          # where LM hits r=0

        is_line = axes.plot(
            is_curve, x_range=[0.1, is_x_max - 0.1], color=DEMAND_BLUE,
        )
        is_label = MathTex("IS", font_size=32, color=DEMAND_BLUE).next_to(
            is_line.get_end(), DR, buff=0.1,
        )

        lm_line = axes.plot(
            lm_curve, x_range=[lm_x_min + 0.1, Y_MAX - 0.5], color=SUPPLY_RED,
        )
        lm_label = MathTex("LM", font_size=32, color=SUPPLY_RED).next_to(
            lm_line.get_end(), UR, buff=0.1,
        )

        self.play(Create(is_line), Write(is_label))
        self.play(Create(lm_line), Write(lm_label))
        self.wait(0.5)

        # Solve for initial equilibrium: IS = LM
        # A/b - Y/(b*m) = (k/h)*Y - M/(Ph)
        # Y* = (A/b + M/(Ph)) / (1/(b*m) + k/h)
        y_star = (A / B_INV + M_OVER_P / H_MONEY) / (
            1 / (B_INV * multiplier) + K_MONEY / H_MONEY
        )
        r_star = lm_curve(y_star)

        eq1 = self.mark_equilibrium(axes, y_star, r_star)
        eq1_labels = self.projection_labels(
            axes, y_star, r_star, "Y^*", "r^*", color=EQUILIBRIUM_GREEN,
        )
        self.play(Create(eq1), Write(eq1_labels))
        self.wait(1)

        # --- ANIMATION ---
        # Fiscal expansion: IS shifts right
        is_x_max_new = min(Y_MAX, (A + DELTA_G) * multiplier)
        is_line_new = axes.plot(
            is_curve_shifted, x_range=[0.1, is_x_max_new - 0.1],
            color=SHIFT_ORANGE,
        )
        is_label_new = MathTex("IS'", font_size=32, color=SHIFT_ORANGE).next_to(
            is_line_new.get_end(), DR, buff=0.1,
        )

        shift_arrow = Arrow(
            axes.c2p(y_star, r_star + 1.5),
            axes.c2p(y_star + 2.5, r_star + 1.5),
            color=SHIFT_ORANGE, stroke_width=3,
        )
        shift_text = Tex(
            r"Fiscal expansion ($\Delta G$)",
            font_size=24, color=SHIFT_ORANGE,
        ).next_to(shift_arrow, UP, buff=0.1)

        self.play(GrowArrow(shift_arrow), Write(shift_text))
        self.wait(0.5)
        self.play(
            TransformFromCopy(is_line, is_line_new),
            Write(is_label_new),
            run_time=1.5,
        )
        self.wait(0.5)

        # New equilibrium
        y_star_new = ((A + DELTA_G) / B_INV + M_OVER_P / H_MONEY) / (
            1 / (B_INV * multiplier) + K_MONEY / H_MONEY
        )
        r_star_new = lm_curve(y_star_new)

        eq2 = self.mark_equilibrium(axes, y_star_new, r_star_new, color=SHIFT_ORANGE)
        eq2_labels = self.projection_labels(
            axes, y_star_new, r_star_new, "Y^{**}", "r^{**}", color=SHIFT_ORANGE,
        )
        self.play(Create(eq2), Write(eq2_labels))
        self.wait(1)

        # Crowding out annotation
        # Full-multiplier Y (if r didn't rise) vs actual Y
        y_full_mult = y_star + DELTA_G * multiplier
        crowding_bracket = BraceBetweenPoints(
            axes.c2p(y_star_new, 0.5),
            axes.c2p(y_full_mult, 0.5),
            direction=DOWN, color=POLICY_PURPLE,
        )
        crowd_label = Tex(
            "Crowding out", font_size=22, color=POLICY_PURPLE,
        ).next_to(crowding_bracket, DOWN, buff=0.1)

        # Show where Y would be without crowding out
        y_no_crowd_dash = DashedLine(
            axes.c2p(y_full_mult, 0), axes.c2p(y_full_mult, r_star),
            color=POLICY_PURPLE, stroke_width=1.5, dash_length=0.08,
        )
        no_crowd_label = MathTex(
            r"Y_{\text{no crowd}}", font_size=20, color=POLICY_PURPLE,
        ).next_to(axes.c2p(y_full_mult, 0), DOWN, buff=0.15)

        self.play(Create(y_no_crowd_dash), Write(no_crowd_label))
        self.play(Create(crowding_bracket), Write(crowd_label))
        self.wait(1)

        # Fade shift arrow
        self.play(FadeOut(shift_arrow), FadeOut(shift_text))

        # --- CONCLUSION ---
        takeaway = Tex(
            r"Fiscal expansion raises $Y$ and $r$; higher $r$ crowds out private investment.",
            font_size=26, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(takeaway))
        self.wait(3)

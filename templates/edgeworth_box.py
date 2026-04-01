"""
Edgeworth box — exchange economy.

Course:  [Course Name]
Topic:   General equilibrium — two-consumer exchange economy
Date:    [Date]

Render:
    manim render -ql edgeworth_box.py EdgeworthBox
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
    POLICY_PURPLE,
    ACCENT,
)

config.background_color = WHITE


class EdgeworthBox(EconScene):
    """Animate an Edgeworth box with indifference curves and the contract curve.

    Total endowment: omega_1 = 10, omega_2 = 8
    Consumer A: U_A = x_A^{0.5} y_A^{0.5}   (origin bottom-left)
    Consumer B: U_B = x_B^{0.5} y_B^{0.5}   (origin top-right)

    Initial endowment: A gets (2, 6), B gets (8, 2).
    Contract curve for equal Cobb-Douglas: y_A = (8/10) x_A  (straight line).
    """

    def construct(self):

        # --- CONSTANTS ---

        W1, W2 = 10, 8          # total good-1, good-2
        eA = np.array([2, 6])   # A's endowment
        BOX_W, BOX_H = 5.5, 4.4  # physical dimensions

        # --- TITLE ---

        title = Tex("Edgeworth Box", color=BLACK, font_size=42)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)

        # --- DRAW THE BOX ---

        origin_A = LEFT * 2.75 + DOWN * 1.5   # bottom-left corner
        origin_B = origin_A + RIGHT * BOX_W + UP * BOX_H  # top-right corner

        box = Rectangle(
            width=BOX_W,
            height=BOX_H,
            color=BLACK,
            stroke_width=2,
        ).move_to(origin_A + RIGHT * BOX_W / 2 + UP * BOX_H / 2)

        label_A = Tex(r"$O_A$", color=DEMAND_BLUE, font_size=28).next_to(
            origin_A, DL, buff=0.1
        )
        label_B = Tex(r"$O_B$", color=SUPPLY_RED, font_size=28).next_to(
            origin_B, UR, buff=0.1
        )

        # Axis labels
        x1_lab = Tex(r"$x_1$", color=BLACK, font_size=24).next_to(box, DOWN, buff=0.15)
        x2_lab = Tex(r"$x_2$", color=BLACK, font_size=24).next_to(box, LEFT, buff=0.15)

        self.play(Create(box), FadeIn(label_A), FadeIn(label_B))
        self.play(FadeIn(x1_lab), FadeIn(x2_lab))
        self.wait(0.3)

        # --- HELPER: data coords -> scene coords ---

        def to_scene(x, y):
            """Map (x, y) in data space [0, W1] x [0, W2] to scene coords."""
            return origin_A + RIGHT * (x / W1 * BOX_W) + UP * (y / W2 * BOX_H)

        # --- ENDOWMENT ---

        e_pos = to_scene(eA[0], eA[1])
        endow_dot = Dot(e_pos, color=SHIFT_ORANGE, radius=0.08)
        endow_label = Tex(r"$\omega$", color=SHIFT_ORANGE, font_size=28).next_to(
            e_pos, UR, buff=0.1
        )

        self.play(FadeIn(endow_dot, scale=0.5), FadeIn(endow_label))
        self.wait(0.5)

        # --- INDIFFERENCE CURVES ---

        # A's IC through endowment: U_A = 2^0.5 * 6^0.5 = sqrt(12)
        u_a = np.sqrt(eA[0] * eA[1])  # ~ 3.46
        u_a_sq = eA[0] * eA[1]        # 12

        # IC for A: y_A = u_a_sq / x_A
        ic_a_points = []
        for x in np.linspace(max(u_a_sq / W2, 0.3), min(W1, u_a_sq / 0.3), 100):
            y = u_a_sq / x
            if 0 < y < W2:
                ic_a_points.append(to_scene(x, y))

        if len(ic_a_points) > 1:
            ic_a = VMobject(color=DEMAND_BLUE, stroke_width=2.5)
            ic_a.set_points_smoothly(ic_a_points)
            ic_a_label = MathTex(
                r"IC_A", color=DEMAND_BLUE, font_size=22
            ).next_to(ic_a_points[-1], RIGHT, buff=0.05)
            self.play(Create(ic_a), FadeIn(ic_a_label), run_time=0.8)

        # B's IC through endowment: B has (8, 2), U_B = sqrt(16) = 4
        eB = np.array([W1 - eA[0], W2 - eA[1]])  # (8, 2)
        u_b_sq = eB[0] * eB[1]  # 16

        # IC for B in A's coordinates: x_B = W1 - x_A, y_B = W2 - y_A
        # U_B^2 = x_B * y_B = (W1 - x_A)(W2 - y_A) = u_b_sq
        # => y_A = W2 - u_b_sq / (W1 - x_A)
        ic_b_points = []
        for x_a in np.linspace(0.3, W1 - u_b_sq / W2 - 0.1, 100):
            denom = W1 - x_a
            if denom > 0.01:
                y_a = W2 - u_b_sq / denom
                if 0 < y_a < W2:
                    ic_b_points.append(to_scene(x_a, y_a))

        if len(ic_b_points) > 1:
            ic_b = VMobject(color=SUPPLY_RED, stroke_width=2.5)
            ic_b.set_points_smoothly(ic_b_points)
            ic_b_label = MathTex(
                r"IC_B", color=SUPPLY_RED, font_size=22
            ).next_to(ic_b_points[0], LEFT, buff=0.05)
            self.play(Create(ic_b), FadeIn(ic_b_label), run_time=0.8)

        self.wait(0.5)

        # --- CONTRACT CURVE ---

        # For equal Cobb-Douglas: y_A / x_A = W2 / W1  =>  y_A = (W2/W1) x_A
        cc_points = [to_scene(x, (W2 / W1) * x) for x in np.linspace(0, W1, 80)]
        cc = DashedVMobject(
            VMobject(color=EQUILIBRIUM_GREEN, stroke_width=2.5).set_points_smoothly(cc_points),
            num_dashes=25,
        )
        cc_label = Tex("Contract curve", color=EQUILIBRIUM_GREEN, font_size=22).next_to(
            to_scene(7, 5.6), RIGHT, buff=0.1
        )

        self.play(Create(cc), FadeIn(cc_label))
        self.wait(0.5)

        # --- LENS: MUTUALLY BENEFICIAL REGION ---

        lens_note = Tex(
            "Shaded: mutual gains from trade",
            color=POLICY_PURPLE,
            font_size=22,
        ).to_corner(UR).shift(DOWN * 0.8)
        self.play(FadeIn(lens_note))
        self.wait(0.5)

        # --- ANIMATE TRADE ---

        # Move endowment toward a Pareto-improving allocation on the contract curve.
        # Target: intersection of CC with the lens, pick (5, 4) which is on CC.
        target = np.array([5, 4])
        target_pos = to_scene(target[0], target[1])

        trade_arrow = Arrow(
            e_pos, target_pos,
            color=EQUILIBRIUM_GREEN,
            buff=0.12,
            stroke_width=3,
        )
        trade_label = Tex("Trade", color=EQUILIBRIUM_GREEN, font_size=24).next_to(
            trade_arrow.get_center(), UL, buff=0.1
        )

        self.play(GrowArrow(trade_arrow), FadeIn(trade_label))
        self.wait(0.3)

        # Move the dot
        new_dot = Dot(target_pos, color=EQUILIBRIUM_GREEN, radius=0.08)
        new_label = MathTex(
            r"(5, 4)", color=EQUILIBRIUM_GREEN, font_size=24
        ).next_to(target_pos, DR, buff=0.1)

        self.play(
            ReplacementTransform(endow_dot.copy(), new_dot),
            FadeIn(new_label),
            run_time=1.2,
        )
        self.wait(0.5)

        # --- PARETO IMPROVEMENT NOTE ---

        pareto_note = VGroup(
            Tex(r"Both consumers better off", color=EQUILIBRIUM_GREEN, font_size=24),
            Tex(r"$U_A$, $U_B$ both increase", color=EQUILIBRIUM_GREEN, font_size=24),
        ).arrange(DOWN, buff=0.15).to_corner(DR).shift(UP * 1)

        self.play(FadeIn(pareto_note))
        self.wait(2)

        # --- CLEANUP ---

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)
        self.wait(0.3)

"""Generic 2D phase diagram (Ramsey model as default example).

Course: Econ 5200/3916
Topic: Phase diagrams, nullclines, saddle-path dynamics
Date: 2026-04-01

Render: manim render -ql phase_diagram.py PhaseDiagram
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: phase_diagram
# Customize the parameters below, then render.
# Default: Ramsey model (c, k) phase diagram.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
# Ramsey model parameters
ALPHA = 0.35       # Capital share
DELTA = 0.05       # Depreciation
RHO = 0.03         # Discount rate (time preference)
N = 0.02           # Population growth

# Axis configuration
X_VAR = "k"        # Horizontal state variable
Y_VAR = "c"        # Vertical control variable
X_MAX = 12
Y_MAX = 3.0
X_LABEL = "k"
Y_LABEL = "c"

# Arrow field density
ARROW_ROWS = 5
ARROW_COLS = 6
# --------------------------------


class PhaseDiagram(EconScene):
    """Phase diagram with nullclines, direction field, and saddle path.

    Course: Econ 5200/3916
    Topic: Dynamic optimization and phase diagrams
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        # Ramsey model dynamics:
        #   dk/dt = f(k) - c - (n + delta)*k
        #   dc/dt = c * (f'(k) - delta - rho) / sigma   (sigma=1 for log utility)
        # Nullclines:
        #   dk/dt = 0  =>  c = f(k) - (n+delta)*k  (hump-shaped)
        #   dc/dt = 0  =>  f'(k) = delta + rho  =>  k = k_gold_mod (vertical line)

        def f(k):
            """Production function."""
            return k ** ALPHA

        def f_prime(k):
            """Marginal product of capital."""
            return ALPHA * k ** (ALPHA - 1)

        # dc/dt = 0 nullcline: f'(k) = delta + rho
        # => alpha * k^(alpha-1) = delta + rho
        # => k_bar = (alpha / (delta + rho))^(1/(1-alpha))
        k_bar = (ALPHA / (DELTA + RHO)) ** (1 / (1 - ALPHA))

        # dk/dt = 0 nullcline: c = f(k) - (n+delta)*k
        def dk_nullcline(k):
            return f(k) - (N + DELTA) * k

        # Steady state
        k_ss = k_bar
        c_ss = dk_nullcline(k_ss)

        axes, labels = self.create_axes(
            x_label=X_LABEL, y_label=Y_LABEL,
            x_range=[0, X_MAX, 2], y_range=[0, Y_MAX, 0.5],
            x_length=7, y_length=5,
            include_numbers=False,
        )
        self.play(Create(axes), *[Write(l) for l in labels])
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Plot dk/dt = 0 nullcline (hump-shaped)
        # Find the peak: f'(k) = n + delta => k_gold = (alpha/(n+delta))^(1/(1-alpha))
        k_gold = (ALPHA / (N + DELTA)) ** (1 / (1 - ALPHA))
        c_gold = dk_nullcline(k_gold)

        # Find where nullcline crosses zero: f(k) = (n+delta)*k => k_max_null
        # k^alpha = (n+delta)*k => k^(alpha-1) = (n+delta) => k = (n+delta)^(1/(alpha-1))
        k_max_null = (N + DELTA) ** (1 / (ALPHA - 1))

        dk_null_curve = axes.plot(
            dk_nullcline,
            x_range=[0.3, min(k_max_null - 0.2, X_MAX - 0.5)],
            color=DEMAND_BLUE, stroke_width=3,
        )
        dk_null_label = MathTex(
            r"\dot{k}=0", font_size=26, color=DEMAND_BLUE,
        ).next_to(dk_null_curve.point_from_proportion(0.15), UL, buff=0.1)

        self.play(Create(dk_null_curve), Write(dk_null_label))
        self.wait(0.5)

        # Plot dc/dt = 0 nullcline (vertical line at k_bar)
        dc_null_line = DashedLine(
            axes.c2p(k_ss, 0), axes.c2p(k_ss, Y_MAX - 0.2),
            color=SUPPLY_RED, stroke_width=3, dash_length=0.15,
        )
        dc_null_label = MathTex(
            r"\dot{c}=0", font_size=26, color=SUPPLY_RED,
        ).next_to(axes.c2p(k_ss, Y_MAX - 0.3), RIGHT, buff=0.1)

        self.play(Create(dc_null_line), Write(dc_null_label))
        self.wait(0.5)

        # Mark steady state
        ss_dot = Dot(axes.c2p(k_ss, c_ss), color=EQUILIBRIUM_GREEN, radius=0.1)
        ss_label = MathTex(
            r"(k^*, c^*)", font_size=24, color=EQUILIBRIUM_GREEN,
        ).next_to(ss_dot, UR, buff=0.15)
        self.play(FadeIn(ss_dot), Write(ss_label))
        self.wait(1)

        # --- ANIMATION ---
        # Direction field arrows in four regions
        arrows = VGroup()
        x_points = np.linspace(1.0, X_MAX - 1.5, ARROW_COLS)
        y_points = np.linspace(0.3, Y_MAX - 0.3, ARROW_ROWS)

        for kp in x_points:
            for cp in y_points:
                # Skip points too close to nullclines
                if abs(kp - k_ss) < 0.6 and abs(cp - dk_nullcline(kp)) < 0.15:
                    continue
                if cp > dk_nullcline(max(kp, 0.3)) + 0.3 and kp < 1.0:
                    continue  # skip infeasible region

                # Compute direction
                dk = f(kp) - cp - (N + DELTA) * kp
                dc = cp * (f_prime(kp) - DELTA - RHO)

                # Normalize arrow length
                magnitude = np.sqrt(dk**2 + dc**2)
                if magnitude < 0.01:
                    continue
                scale = 0.35 / max(magnitude, 0.5)
                dk_s = dk * scale
                dc_s = dc * scale

                start = axes.c2p(kp, cp)
                end = axes.c2p(kp + dk_s, cp + dc_s)

                arrow = Arrow(
                    start, end,
                    color=DWL_GRAY, stroke_width=1.5,
                    max_tip_length_to_length_ratio=0.3,
                    buff=0,
                )
                arrows.add(arrow)

        self.play(
            LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.02),
            run_time=2,
        )
        self.wait(1)

        # Saddle path (approximate by simulating backward from near steady state)
        # Upper branch: start slightly above ss, integrate backward
        # Lower branch: start slightly below ss, integrate backward
        def simulate_saddle(k0, c0, dt=0.05, steps=120, forward=False):
            """Simulate trajectory. forward=False for backward integration."""
            path = [(k0, c0)]
            k, c = k0, c0
            sign = 1 if forward else -1
            for _ in range(steps):
                dk = f(k) - c - (N + DELTA) * k
                dc = c * (f_prime(k) - DELTA - RHO)
                k += sign * dk * dt
                c += sign * dc * dt
                if k < 0.2 or k > X_MAX - 0.5 or c < 0.05 or c > Y_MAX - 0.1:
                    break
                path.append((k, c))
            return path

        # Perturb along the stable eigenvector direction (roughly)
        eps = 0.08
        # Branch approaching from below-left
        path_lower = simulate_saddle(k_ss - eps, c_ss - eps * 0.5, forward=False)
        path_lower.reverse()
        path_lower.extend(simulate_saddle(k_ss - eps * 0.3, c_ss - eps * 0.15, forward=True, steps=20))

        # Branch approaching from above-right
        path_upper = simulate_saddle(k_ss + eps, c_ss + eps * 0.5, forward=False)
        path_upper.reverse()
        path_upper.extend(simulate_saddle(k_ss + eps * 0.3, c_ss + eps * 0.15, forward=True, steps=20))

        def draw_path(path_points, color):
            if len(path_points) < 2:
                return VGroup()
            coords = [axes.c2p(k, c) for k, c in path_points]
            line = VMobject(color=color, stroke_width=3)
            line.set_points_smoothly(coords)
            return line

        saddle_lower = draw_path(path_lower, POLICY_PURPLE)
        saddle_upper = draw_path(path_upper, POLICY_PURPLE)
        saddle_label = Tex(
            "Saddle path", font_size=24, color=POLICY_PURPLE,
        ).next_to(axes.c2p(k_ss - 2, c_ss - 0.5), DL, buff=0.1)

        self.play(
            Create(saddle_lower), Create(saddle_upper),
            Write(saddle_label),
            run_time=2,
        )
        self.wait(1)

        # Region labels
        region_font = 20
        # Region I: k < k*, c > c_nullcline => dk<0, dc<0 (NW arrows)
        r1 = MathTex(r"\swarrow", font_size=36, color=DWL_GRAY).move_to(
            axes.c2p(k_ss * 0.4, c_ss * 1.3)
        )
        # Region II: k > k*, c > c_nullcline => dk<0 maybe, dc>0 (SE quadrant top)
        r2 = MathTex(r"\searrow", font_size=36, color=DWL_GRAY).move_to(
            axes.c2p(k_ss * 1.5, c_ss * 1.3)
        )
        # Region III: k > k*, c < c_nullcline => dk>0, dc>0 (NE arrows)
        r3 = MathTex(r"\nearrow", font_size=36, color=DWL_GRAY).move_to(
            axes.c2p(k_ss * 1.5, c_ss * 0.4)
        )
        # Region IV: k < k*, c < c_nullcline => dk>0, dc<0 (SE arrows from left)
        r4 = MathTex(r"\nearrow", font_size=36, color=DWL_GRAY).move_to(
            axes.c2p(k_ss * 0.4, c_ss * 0.4)
        )

        self.play(FadeIn(r1), FadeIn(r2), FadeIn(r3), FadeIn(r4))
        self.wait(1)

        # --- CONCLUSION ---
        takeaway = Tex(
            r"Only the saddle path converges to the steady state $(k^*, c^*)$.",
            font_size=26, color=BLACK,
        ).to_edge(DOWN)
        self.play(Write(takeaway))
        self.wait(3)

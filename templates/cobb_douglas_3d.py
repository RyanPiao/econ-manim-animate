"""3D Cobb-Douglas production/utility surface with isoquants.

Course: Econ 5200/3916
Topic: Production functions, isoquants, returns to scale
Date: 2026-04-01

Render: manim render -ql cobb_douglas_3d.py CobbDouglas3D
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: cobb_douglas_3d
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
A_TFP = 1.0        # Total factor productivity
ALPHA = 0.4        # Capital (or x) exponent
# Output: Y = A * K^alpha * L^(1-alpha)

# Axis ranges
K_MAX = 5.0        # Capital (x-axis) range
L_MAX = 5.0        # Labor (y-axis) range
Y_MAX = 5.0        # Output (z-axis) range

# Isoquant levels to display
ISOQUANT_LEVELS = [1.0, 2.0, 3.0]

# Camera angles
PHI_START = 65      # Polar angle (degrees from top)
THETA_START = -45   # Azimuthal angle (degrees)
ROTATION_RATE = 0.12  # Ambient rotation speed (rad/s)
ROTATION_TIME = 8     # Seconds of ambient rotation
# --------------------------------


class CobbDouglas3D(ThreeDScene):
    """3D Cobb-Douglas surface with isoquants and camera rotation.

    Course: Econ 5200/3916
    Topic: Production functions and isoquant geometry
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        self.set_camera_orientation(
            phi=PHI_START * DEGREES,
            theta=THETA_START * DEGREES,
        )

        def production(k, l):
            """Cobb-Douglas: Y = A * K^alpha * L^(1-alpha)."""
            return A_TFP * (k ** ALPHA) * (l ** (1 - ALPHA))

        axes = ThreeDAxes(
            x_range=[0, K_MAX, 1],
            y_range=[0, L_MAX, 1],
            z_range=[0, Y_MAX, 1],
            x_length=5, y_length=5, z_length=4,
            axis_config={"color": BLACK, "include_numbers": False},
        )

        # Axis labels
        x_lab = MathTex("K", font_size=30, color=BLACK).next_to(
            axes.x_axis.get_end(), RIGHT + DOWN, buff=0.15,
        )
        y_lab = MathTex("L", font_size=30, color=BLACK).next_to(
            axes.y_axis.get_end(), UP + LEFT, buff=0.15,
        )
        z_lab = MathTex("Y", font_size=30, color=BLACK).next_to(
            axes.z_axis.get_end(), UP, buff=0.15,
        )

        self.play(Create(axes), run_time=1.5)
        self.add_fixed_orientation_mobjects(x_lab, y_lab, z_lab)
        self.play(Write(x_lab), Write(y_lab), Write(z_lab))
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Production surface
        surface = Surface(
            lambda u, v: axes.c2p(u, v, min(production(u, v), Y_MAX - 0.1)),
            u_range=[0.05, K_MAX - 0.3],
            v_range=[0.05, L_MAX - 0.3],
            resolution=(40, 40),
            fill_opacity=0.6,
        )
        surface.set_style(fill_color=DEMAND_BLUE)
        surface.set_fill_by_value(
            axes=axes,
            colorscale=[
                (CS_LIGHT_BLUE, 0),
                (DEMAND_BLUE, Y_MAX * 0.5),
                (ACCENT, Y_MAX),
            ],
            axis=2,
        )

        # Equation label
        eq_label = MathTex(
            r"Y = K^{" + str(ALPHA) + r"} L^{" + str(round(1 - ALPHA, 2)) + r"}",
            font_size=28, color=BLACK,
        )
        self.add_fixed_in_frame_mobjects(eq_label)
        eq_label.to_corner(UL, buff=0.4)

        self.play(Create(surface), Write(eq_label), run_time=2.5)
        self.wait(1)

        # --- ANIMATION ---
        # Draw isoquants on the surface
        isoquant_curves = VGroup()
        isoquant_colors = [SHIFT_ORANGE, EQUILIBRIUM_GREEN, POLICY_PURPLE]

        for i, y_level in enumerate(ISOQUANT_LEVELS):
            color = isoquant_colors[i % len(isoquant_colors)]

            # Isoquant on surface: for given Y, K ranges, solve L = (Y / (A * K^alpha))^(1/(1-alpha))
            def iso_on_surface(t, yl=y_level):
                k = t
                l_val = (yl / (A_TFP * k ** ALPHA)) ** (1 / (1 - ALPHA))
                if l_val > L_MAX - 0.3 or l_val < 0.05:
                    return axes.c2p(k, 0.05, 0)
                return axes.c2p(k, l_val, yl)

            # Find valid K range for this isoquant
            # L = (Y/(A*K^a))^(1/(1-a)) <= L_MAX => K >= (Y/(A*L_MAX^(1-a)))^(1/a)
            k_min_iso = max(0.1, (y_level / (A_TFP * (L_MAX - 0.3) ** (1 - ALPHA))) ** (1 / ALPHA))
            # L >= 0.05 => K <= (Y/(A*0.05^(1-a)))^(1/a)
            k_max_iso = min(K_MAX - 0.3, (y_level / (A_TFP * 0.05 ** (1 - ALPHA))) ** (1 / ALPHA))

            if k_min_iso >= k_max_iso:
                continue

            iso_curve = ParametricFunction(
                iso_on_surface,
                t_range=[k_min_iso, k_max_iso, 0.05],
                color=color, stroke_width=3,
            )
            isoquant_curves.add(iso_curve)

        self.play(
            LaggedStart(*[Create(c) for c in isoquant_curves], lag_ratio=0.3),
            run_time=2,
        )
        self.wait(1)

        # Isoquant label
        iso_label = Tex(
            "Isoquants on surface", font_size=24, color=SHIFT_ORANGE,
        )
        self.add_fixed_in_frame_mobjects(iso_label)
        iso_label.to_corner(UR, buff=0.4)
        self.play(Write(iso_label))
        self.wait(0.5)

        # Project isoquants down to the KL-plane (z=0)
        projected_curves = VGroup()
        for i, y_level in enumerate(ISOQUANT_LEVELS):
            color = isoquant_colors[i % len(isoquant_colors)]

            def iso_projected(t, yl=y_level):
                k = t
                l_val = (yl / (A_TFP * k ** ALPHA)) ** (1 / (1 - ALPHA))
                if l_val > L_MAX - 0.3 or l_val < 0.05:
                    return axes.c2p(k, 0.05, 0)
                return axes.c2p(k, l_val, 0)

            k_min_iso = max(0.1, (y_level / (A_TFP * (L_MAX - 0.3) ** (1 - ALPHA))) ** (1 / ALPHA))
            k_max_iso = min(K_MAX - 0.3, (y_level / (A_TFP * 0.05 ** (1 - ALPHA))) ** (1 / ALPHA))

            if k_min_iso >= k_max_iso:
                continue

            proj_curve = ParametricFunction(
                iso_projected,
                t_range=[k_min_iso, k_max_iso, 0.05],
                color=color, stroke_width=2, stroke_opacity=0.7,
            )
            projected_curves.add(proj_curve)

            # Y-level label near midpoint of projected isoquant
            k_mid = (k_min_iso + k_max_iso) / 2
            l_mid = (y_level / (A_TFP * k_mid ** ALPHA)) ** (1 / (1 - ALPHA))
            level_label = MathTex(
                f"Y={y_level:.0f}", font_size=18, color=color,
            ).move_to(axes.c2p(k_mid + 0.3, l_mid + 0.3, 0))
            projected_curves.add(level_label)

        proj_label = Tex(
            "Projected to KL-plane", font_size=24, color=DWL_GRAY,
        )
        self.add_fixed_in_frame_mobjects(proj_label)
        proj_label.next_to(iso_label, DOWN, buff=0.2)

        self.play(
            LaggedStart(*[Create(c) for c in projected_curves], lag_ratio=0.2),
            Write(proj_label),
            run_time=2,
        )
        self.wait(1)

        # Camera rotation to show multiple angles
        self.begin_ambient_camera_rotation(rate=ROTATION_RATE)
        self.wait(ROTATION_TIME)
        self.stop_ambient_camera_rotation()

        # --- CONCLUSION ---
        conclusion = Tex(
            r"Cobb-Douglas: smooth, convex isoquants with constant returns to scale.",
            font_size=24, color=BLACK,
        )
        self.add_fixed_in_frame_mobjects(conclusion)
        conclusion.to_edge(DOWN, buff=0.3)
        self.play(Write(conclusion))
        self.wait(3)

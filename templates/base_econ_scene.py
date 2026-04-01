"""Base scene class and color constants for economics Manim animations.

All template files import from this module. It provides:
- Color constants for consistent visual language
- EconScene base class with helper methods for axes, equilibrium marks, etc.
"""

from manim import *
import numpy as np

config.background_color = WHITE

# ============================================================
# COLOR CONSTANTS
# ============================================================
SUPPLY_RED = "#ef4444"
DEMAND_BLUE = "#3b82f6"
EQUILIBRIUM_GREEN = "#10b981"
SHIFT_ORANGE = "#f97316"
POLICY_PURPLE = "#8b5cf6"
DWL_GRAY = "#6b7280"
CS_LIGHT_BLUE = "#93c5fd"
PS_LIGHT_RED = "#fca5a5"
ACCENT = "#1357c9"


# ============================================================
# BASE SCENE
# ============================================================
class EconScene(Scene):
    """Base class for 2D economics animations.

    Provides helper methods for common economics graph elements:
    axes, equilibrium markers, dashed projection lines, and labels.
    """

    def create_axes(
        self,
        x_label="Q",
        y_label="P",
        x_range=None,
        y_range=None,
        x_length=6,
        y_length=5,
        include_numbers=True,
    ):
        """Create standard positive-quadrant axes with LaTeX labels.

        Returns (axes, [x_label_mob, y_label_mob]).
        """
        if x_range is None:
            x_range = [0, 12, 2]
        if y_range is None:
            y_range = [0, 12, 2]

        axes = Axes(
            x_range=x_range,
            y_range=y_range,
            x_length=x_length,
            y_length=y_length,
            axis_config={
                "color": BLACK,
                "include_numbers": include_numbers,
                "font_size": 24,
            },
            tips=True,
        )
        x_lab = axes.get_x_axis_label(
            MathTex(x_label, color=BLACK), edge=DOWN, direction=DOWN
        )
        y_lab = axes.get_y_axis_label(
            MathTex(y_label, color=BLACK), edge=LEFT, direction=LEFT
        )
        return axes, [x_lab, y_lab]

    def mark_equilibrium(self, axes, x_star, y_star, label=None, color=None):
        """Create dot + dashed projection lines at an equilibrium point.

        Returns a VGroup of (dot, h_dash, v_dash, [label]).
        """
        if color is None:
            color = EQUILIBRIUM_GREEN
        point = axes.c2p(x_star, y_star)
        dot = Dot(point, color=color, radius=0.08)
        h_dash = DashedLine(
            axes.c2p(0, y_star), point,
            color=color, stroke_width=1.5, dash_length=0.1,
        )
        v_dash = DashedLine(
            axes.c2p(x_star, 0), point,
            color=color, stroke_width=1.5, dash_length=0.1,
        )
        group = VGroup(dot, h_dash, v_dash)
        if label is not None:
            lab = MathTex(label, font_size=24, color=color).next_to(dot, UR, buff=0.1)
            group.add(lab)
        return group

    def projection_labels(self, axes, x_val, y_val, x_text, y_text, color=None):
        """Add numeric/symbolic labels on the axes at projection points."""
        if color is None:
            color = EQUILIBRIUM_GREEN
        x_lab = MathTex(x_text, font_size=22, color=color).next_to(
            axes.c2p(x_val, 0), DOWN, buff=0.15
        )
        y_lab = MathTex(y_text, font_size=22, color=color).next_to(
            axes.c2p(0, y_val), LEFT, buff=0.15
        )
        return VGroup(x_lab, y_lab)

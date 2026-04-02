"""
Animation #1: Splitting the Feature Space — 3D Decision Boundary Builder

Shows how a decision tree recursively partitions 3D feature space into
rectangular regions using axis-aligned splits. Demonstrates:
- Each split = a plane through the space
- Deeper trees = more boxes = more complex (overfitting)
- Pruning trades variance for bias

Course:  Econ 5200 / 3916
Topic:   Lecture 19 — Tree-Based Models: Decision Trees
Date:    2026-04-01

Render:
    manim render -ql tree_splits_3d.py DecisionTreeSplits3D
    manim render -qm tree_splits_3d.py DecisionTreeSplits3D   # 720p lecture
"""

from manim import *
import numpy as np

config.background_color = WHITE

# Colors
CLASS_GREEN = "#10b981"    # no-default
CLASS_RED = "#ef4444"      # default
SPLIT_BLUE = "#3b82f6"
SPLIT_PURPLE = "#8b5cf6"
SPLIT_ORANGE = "#f97316"
ACCENT = "#1357c9"
BOX_COLOR = "#93c5fd"

np.random.seed(42)


def generate_data(n=200):
    """Generate synthetic 3D classification data.

    Loosely: higher income + higher credit score → no default.
    """
    income = np.random.uniform(20, 90, n)         # $K
    credit = np.random.uniform(500, 800, n)        # score
    loan = np.random.uniform(5, 40, n)             # $K

    # Decision boundary: default if low income AND low credit, or very high loan
    prob = 1 / (1 + np.exp(0.08 * (income - 50) + 0.01 * (credit - 640) - 0.04 * (loan - 20)))
    labels = (np.random.random(n) < prob).astype(int)

    return income, credit, loan, labels


class DecisionTreeSplits3D(ThreeDScene):
    """Animate a decision tree recursively splitting 3D feature space."""

    def construct(self):
        # ── Data ───────────────────────────────────────────────
        income, credit, loan, labels = generate_data(180)

        # Axis ranges for normalization
        INC_MIN, INC_MAX = 20, 90
        CRE_MIN, CRE_MAX = 500, 800
        LOA_MIN, LOA_MAX = 5, 40
        AX_LEN = 5

        def to_axes(inc, cre, loa):
            """Map data coordinates to axis coordinates."""
            x = (inc - INC_MIN) / (INC_MAX - INC_MIN) * AX_LEN
            y = (cre - CRE_MIN) / (CRE_MAX - CRE_MIN) * AX_LEN
            z = (loa - LOA_MIN) / (LOA_MAX - LOA_MIN) * 4
            return x, y, z

        # ── SETUP: Axes ───────────────────────────────────────
        axes = ThreeDAxes(
            x_range=[0, AX_LEN, 1],
            y_range=[0, AX_LEN, 1],
            z_range=[0, 4, 1],
            x_length=AX_LEN, y_length=AX_LEN, z_length=4,
            axis_config={"color": BLACK, "include_numbers": False, "include_ticks": True},
        )

        # Axis labels (fixed in frame so they don't rotate)
        x_lab = Text("Income ($K)", font_size=18, color=BLACK)
        y_lab = Text("Credit Score", font_size=18, color=BLACK)
        z_lab = Text("Loan ($K)", font_size=18, color=BLACK)
        x_lab.next_to(axes.x_axis, DOWN + RIGHT, buff=0.2)
        y_lab.next_to(axes.y_axis, DOWN + LEFT, buff=0.2)
        z_lab.next_to(axes.z_axis, UP, buff=0.2)

        self.set_camera_orientation(phi=70 * DEGREES, theta=-40 * DEGREES)

        # ── TITLE ─────────────────────────────────────────────
        title = Text("Decision Tree: Splitting Feature Space",
                      color=BLACK, font_size=32, weight=BOLD)
        title.to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title))
        self.wait(0.3)

        # ── AXES + DATA CLOUD ─────────────────────────────────
        self.play(Create(axes), run_time=1)
        self.add_fixed_orientation_mobjects(x_lab, y_lab, z_lab)
        self.play(FadeIn(x_lab), FadeIn(y_lab), FadeIn(z_lab))

        # Create dots
        dots = VGroup()
        for i in range(len(income)):
            x, y, z = to_axes(income[i], credit[i], loan[i])
            color = CLASS_RED if labels[i] == 1 else CLASS_GREEN
            dot = Dot3D(
                point=axes.c2p(x, y, z),
                color=color,
                radius=0.04,
            )
            dots.add(dot)

        self.play(FadeIn(dots, lag_ratio=0.01), run_time=1.5)
        self.wait(0.5)

        # Start slow rotation
        self.begin_ambient_camera_rotation(rate=0.08)

        # ── Helper: create a split plane ──────────────────────
        def make_split_plane(axis, value, color, x_bounds=(0, AX_LEN),
                             y_bounds=(0, AX_LEN), z_bounds=(0, 4)):
            """Create a translucent plane at a split point."""
            if axis == "x":
                plane = Surface(
                    lambda u, v: axes.c2p(value, u, v),
                    u_range=[y_bounds[0], y_bounds[1]],
                    v_range=[z_bounds[0], z_bounds[1]],
                    resolution=(8, 8),
                    fill_color=color,
                    fill_opacity=0.18,
                    stroke_color=color,
                    stroke_width=1,
                    stroke_opacity=0.5,
                )
            elif axis == "y":
                plane = Surface(
                    lambda u, v: axes.c2p(u, value, v),
                    u_range=[x_bounds[0], x_bounds[1]],
                    v_range=[z_bounds[0], z_bounds[1]],
                    resolution=(8, 8),
                    fill_color=color,
                    fill_opacity=0.18,
                    stroke_color=color,
                    stroke_width=1,
                    stroke_opacity=0.5,
                )
            else:  # z
                plane = Surface(
                    lambda u, v: axes.c2p(u, v, value),
                    u_range=[x_bounds[0], x_bounds[1]],
                    v_range=[y_bounds[0], y_bounds[1]],
                    resolution=(8, 8),
                    fill_color=color,
                    fill_opacity=0.18,
                    stroke_color=color,
                    stroke_width=1,
                    stroke_opacity=0.5,
                )
            return plane

        # ── SPLIT 1: Income < $52K (x-axis split) ────────────
        split1_val = (52 - INC_MIN) / (INC_MAX - INC_MIN) * AX_LEN
        plane1 = make_split_plane("x", split1_val, SPLIT_BLUE)

        label1 = Text("Split 1: Income < $52K", font_size=22, color=SPLIT_BLUE)
        gini1 = Text("Gini: 0.48 → 0.38", font_size=18, color=SPLIT_BLUE)
        info1 = VGroup(label1, gini1).arrange(DOWN, buff=0.1)
        info1.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(info1)

        self.play(Create(plane1), FadeIn(info1), run_time=1.5)
        self.wait(1)

        # ── SPLIT 2: Credit Score < 650 (y-axis, left side) ──
        split2_val = (650 - CRE_MIN) / (CRE_MAX - CRE_MIN) * AX_LEN
        plane2 = make_split_plane("y", split2_val, SPLIT_PURPLE,
                                  x_bounds=(0, split1_val))

        label2 = Text("Split 2: Credit < 650", font_size=22, color=SPLIT_PURPLE)
        gini2 = Text("(left branch) Gini: 0.38 → 0.21", font_size=18, color=SPLIT_PURPLE)
        info2 = VGroup(label2, gini2).arrange(DOWN, buff=0.1)
        info2.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(info2)

        self.play(FadeOut(info1), run_time=0.3)
        self.play(Create(plane2), FadeIn(info2), run_time=1.5)
        self.wait(1)

        # ── SPLIT 3: Loan > $22K (z-axis, right side) ────────
        split3_val = (22 - LOA_MIN) / (LOA_MAX - LOA_MIN) * 4
        plane3 = make_split_plane("z", split3_val, SPLIT_ORANGE,
                                  x_bounds=(split1_val, AX_LEN))

        label3 = Text("Split 3: Loan > $22K", font_size=22, color=SPLIT_ORANGE)
        gini3 = Text("(right branch) Gini: 0.44 → 0.30", font_size=18, color=SPLIT_ORANGE)
        info3 = VGroup(label3, gini3).arrange(DOWN, buff=0.1)
        info3.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(info3)

        self.play(FadeOut(info2), run_time=0.3)
        self.play(Create(plane3), FadeIn(info3), run_time=1.5)
        self.wait(1)

        # ── DEPTH EXPLOSION (many more planes) ────────────────
        self.play(FadeOut(info3), run_time=0.3)

        depth_text = Text("Increasing tree depth...", font_size=22, color=ACCENT)
        depth_text.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(depth_text)
        self.play(FadeIn(depth_text))

        # Generate many additional split planes
        extra_planes = VGroup()
        rng = np.random.RandomState(123)

        # Simulate deeper splits — random axis-aligned planes in sub-regions
        for _ in range(25):
            ax_choice = rng.choice(["x", "y", "z"])
            if ax_choice == "x":
                val = rng.uniform(0.5, AX_LEN - 0.5)
                yb = sorted(rng.uniform(0, AX_LEN, 2))
                zb = sorted(rng.uniform(0, 4, 2))
                p = make_split_plane("x", val, ACCENT, y_bounds=yb, z_bounds=zb)
            elif ax_choice == "y":
                val = rng.uniform(0.5, AX_LEN - 0.5)
                xb = sorted(rng.uniform(0, AX_LEN, 2))
                zb = sorted(rng.uniform(0, 4, 2))
                p = make_split_plane("y", val, ACCENT, x_bounds=xb, z_bounds=zb)
            else:
                val = rng.uniform(0.5, 3.5)
                xb = sorted(rng.uniform(0, AX_LEN, 2))
                yb = sorted(rng.uniform(0, AX_LEN, 2))
                p = make_split_plane("z", val, ACCENT, x_bounds=xb, y_bounds=yb)
            extra_planes.add(p)

        # Animate in batches
        batch_size = 5
        for i in range(0, len(extra_planes), batch_size):
            batch = extra_planes[i:i + batch_size]
            self.play(*[Create(p) for p in batch], run_time=0.6)

        self.play(FadeOut(depth_text), run_time=0.3)

        overfit_text = Text("Depth 15: Hundreds of tiny leaves", font_size=22, color=CLASS_RED)
        overfit_sub = Text("Each leaf memorizes a few training points — overfitting!",
                          font_size=18, color=CLASS_RED)
        overfit_group = VGroup(overfit_text, overfit_sub).arrange(DOWN, buff=0.1)
        overfit_group.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(overfit_group)
        self.play(FadeIn(overfit_group))
        self.wait(2)

        # ── PRUNED TREE: fade deep splits, keep first 3 ──────
        self.play(
            FadeOut(extra_planes),
            FadeOut(overfit_group),
            run_time=1,
        )

        prune_text = Text("Pruned tree (depth 3): Simpler, fewer leaves",
                         font_size=22, color=CLASS_GREEN)
        prune_sub = Text("Less variance, slightly more bias — better generalization",
                        font_size=18, color=CLASS_GREEN)
        prune_group = VGroup(prune_text, prune_sub).arrange(DOWN, buff=0.1)
        prune_group.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(prune_group)
        self.play(FadeIn(prune_group))

        # Highlight the 3 clean planes
        self.play(
            plane1.animate.set_fill(opacity=0.3),
            plane2.animate.set_fill(opacity=0.3),
            plane3.animate.set_fill(opacity=0.3),
            run_time=1,
        )
        self.wait(2)

        # ── CONCLUSION ────────────────────────────────────────
        self.stop_ambient_camera_rotation()
        self.play(FadeOut(prune_group), run_time=0.3)

        conclusion = Text("But what if we grew MANY different trees?",
                         font_size=24, color=ACCENT, weight=BOLD)
        conclusion.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(conclusion)
        self.play(FadeIn(conclusion))
        self.wait(2)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

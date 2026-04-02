"""
Animation #2: Forest of Trees — Variance Reduction via Ensemble

Shows why averaging many overfit decision trees produces a smooth,
stable prediction surface. The core "aha" of Random Forests:
- Single tree = blocky staircase (high variance)
- Many trees averaged = smooth surface approaching truth
- Variance formula: Var = rho*sigma^2 + (1-rho)*sigma^2/B

Course:  Econ 5200 / 3916
Topic:   Lecture 19 — Tree-Based Models: Random Forests
Date:    2026-04-01

Render:
    manim render -ql forest_variance_3d.py ForestVarianceReduction3D
    manim render -qm forest_variance_3d.py ForestVarianceReduction3D   # 720p
"""

from manim import *
import numpy as np

config.background_color = WHITE

# Colors
CLASS_GREEN = "#10b981"
CLASS_RED = "#ef4444"
SPLIT_BLUE = "#3b82f6"
TRUE_GOLD = "#eab308"
ENSEMBLE_BLUE = "#1357c9"
ACCENT = "#1357c9"
TREE_COLORS = ["#ef4444", "#3b82f6", "#8b5cf6", "#f97316", "#10b981"]

np.random.seed(42)

# ── Grid resolution for surfaces ──
RES = 30
AX_LEN = 5
Z_MAX = 4


def true_function(x, y):
    """True underlying function: a smooth surface.

    Think of it as: Default probability as a function of
    Income (x) and Credit Score (y).
    """
    return (
        2.0
        + 1.2 * np.sin(0.8 * x)
        + 0.8 * np.cos(0.6 * y)
        - 0.3 * x * y / AX_LEN
        + 0.5 * np.exp(-((x - 2.5) ** 2 + (y - 2.5) ** 2) / 3)
    )


def build_tree_surface(seed, depth=4):
    """Build a piecewise-constant 'decision tree' approximation.

    Recursively splits the grid into rectangles,
    assigning the mean of the true function + noise in each leaf.
    Returns a function (x, y) -> z.
    """
    rng = np.random.RandomState(seed)

    # Sample noisy training data for this bootstrap
    n_train = 120
    xs = rng.uniform(0, AX_LEN, n_train)
    ys = rng.uniform(0, AX_LEN, n_train)
    zs = np.array([true_function(x, y) for x, y in zip(xs, ys)])
    zs += rng.normal(0, 0.5, n_train)  # noise

    # Build a simple recursive tree
    regions = []  # list of (x_lo, x_hi, y_lo, y_hi, value)

    def split(x_lo, x_hi, y_lo, y_hi, d):
        mask = (xs >= x_lo) & (xs < x_hi) & (ys >= y_lo) & (ys < y_hi)
        count = mask.sum()

        if d >= depth or count < 4:
            val = zs[mask].mean() if count > 0 else 2.0
            regions.append((x_lo, x_hi, y_lo, y_hi, val))
            return

        # Random axis and split point (like random forest)
        if rng.random() < 0.5:
            # split on x
            candidates = xs[mask]
            if len(candidates) < 2:
                regions.append((x_lo, x_hi, y_lo, y_hi, zs[mask].mean() if count > 0 else 2.0))
                return
            sp = rng.choice(candidates)
            sp = np.clip(sp, x_lo + 0.1, x_hi - 0.1)
            split(x_lo, sp, y_lo, y_hi, d + 1)
            split(sp, x_hi, y_lo, y_hi, d + 1)
        else:
            # split on y
            candidates = ys[mask]
            if len(candidates) < 2:
                regions.append((x_lo, x_hi, y_lo, y_hi, zs[mask].mean() if count > 0 else 2.0))
                return
            sp = rng.choice(candidates)
            sp = np.clip(sp, y_lo + 0.1, y_hi - 0.1)
            split(x_lo, x_hi, y_lo, sp, d + 1)
            split(x_lo, x_hi, sp, y_hi, d + 1)

    split(0, AX_LEN, 0, AX_LEN, 0)

    def predict(x, y):
        for x_lo, x_hi, y_lo, y_hi, val in regions:
            if x_lo <= x < x_hi and y_lo <= y < y_hi:
                return val
        return 2.0  # fallback

    return predict


# Pre-compute tree surfaces for deterministic playback
NUM_TREES = 50
tree_funcs = [build_tree_surface(seed=i * 7 + 3, depth=5) for i in range(NUM_TREES)]


def ensemble_function(x, y, n_trees):
    """Average the first n_trees predictions."""
    n = min(n_trees, len(tree_funcs))
    if n == 0:
        return true_function(x, y)
    total = sum(tree_funcs[i](x, y) for i in range(n))
    return total / n


class ForestVarianceReduction3D(ThreeDScene):
    """Animate how averaging many trees smooths the prediction surface."""

    def construct(self):
        # ── AXES ──────────────────────────────────────────────
        axes = ThreeDAxes(
            x_range=[0, AX_LEN, 1],
            y_range=[0, AX_LEN, 1],
            z_range=[0, Z_MAX, 1],
            x_length=AX_LEN, y_length=AX_LEN, z_length=3.5,
            axis_config={"color": BLACK, "include_numbers": False, "include_ticks": True},
        )

        x_lab = Text("Income", font_size=16, color=BLACK)
        y_lab = Text("Credit Score", font_size=16, color=BLACK)
        z_lab = Text("Default Prob", font_size=16, color=BLACK)
        x_lab.next_to(axes.x_axis, DOWN + RIGHT, buff=0.2)
        y_lab.next_to(axes.y_axis, DOWN + LEFT, buff=0.2)
        z_lab.next_to(axes.z_axis, UP, buff=0.2)

        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        # ── TITLE ─────────────────────────────────────────────
        title = Text("Random Forest: Averaging Reduces Variance",
                      color=BLACK, font_size=30, weight=BOLD)
        title.to_edge(UP)
        self.add_fixed_in_frame_mobjects(title)
        self.play(FadeIn(title))

        self.play(Create(axes), run_time=1)
        self.add_fixed_orientation_mobjects(x_lab, y_lab, z_lab)
        self.play(FadeIn(x_lab), FadeIn(y_lab), FadeIn(z_lab))
        self.wait(0.3)

        # ── TRUE SURFACE ─────────────────────────────────────
        eps = 0.01
        true_surface = Surface(
            lambda u, v: axes.c2p(u, v, np.clip(true_function(u, v), 0, Z_MAX)),
            u_range=[eps, AX_LEN - eps],
            v_range=[eps, AX_LEN - eps],
            resolution=(RES, RES),
            fill_color=TRUE_GOLD,
            fill_opacity=0.35,
            stroke_color=TRUE_GOLD,
            stroke_width=0.5,
            stroke_opacity=0.6,
        )

        true_label = Text("True relationship (unknown)", font_size=20, color=TRUE_GOLD)
        true_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(true_label)

        self.play(Create(true_surface), FadeIn(true_label), run_time=1.5)
        self.wait(1)

        self.begin_ambient_camera_rotation(rate=0.06)

        # ── SINGLE TREE (B=1) ────────────────────────────────
        tree1_func = tree_funcs[0]
        tree1_surface = Surface(
            lambda u, v: axes.c2p(u, v, np.clip(tree1_func(u, v), 0, Z_MAX)),
            u_range=[eps, AX_LEN - eps],
            v_range=[eps, AX_LEN - eps],
            resolution=(RES, RES),
            fill_color=CLASS_RED,
            fill_opacity=0.45,
            stroke_color=CLASS_RED,
            stroke_width=0.3,
            stroke_opacity=0.4,
        )

        self.play(FadeOut(true_label), run_time=0.3)
        tree1_label = Text("B = 1 tree: Low bias, HIGH variance", font_size=20, color=CLASS_RED)
        tree1_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(tree1_label)

        self.play(Create(tree1_surface), FadeIn(tree1_label), run_time=1.5)
        self.wait(1.5)

        # ── SHOW 5 DIFFERENT TREES ────────────────────────────
        self.play(FadeOut(tree1_surface), FadeOut(tree1_label), run_time=0.5)

        diversity_label = Text("Each bootstrap sample grows a different tree",
                              font_size=20, color=ACCENT)
        diversity_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(diversity_label)
        self.play(FadeIn(diversity_label))

        # Show 5 trees one at a time, quickly
        tree_surfaces = []
        for i in range(5):
            tf = tree_funcs[i]
            col = TREE_COLORS[i]
            ts = Surface(
                lambda u, v, f=tf: axes.c2p(u, v, np.clip(f(u, v), 0, Z_MAX)),
                u_range=[eps, AX_LEN - eps],
                v_range=[eps, AX_LEN - eps],
                resolution=(RES, RES),
                fill_color=col,
                fill_opacity=0.3,
                stroke_color=col,
                stroke_width=0.3,
                stroke_opacity=0.3,
            )
            tree_surfaces.append(ts)

            counter = Text(f"Tree {i + 1}", font_size=18, color=col)
            counter.to_corner(UL).shift(DOWN * 0.8)
            self.add_fixed_in_frame_mobjects(counter)

            self.play(Create(ts), FadeIn(counter), run_time=0.7)
            self.wait(0.3)
            if i < 4:
                self.play(FadeOut(counter), run_time=0.2)
            else:
                self.play(FadeOut(counter), run_time=0.2)

        self.wait(0.5)

        # ── AVERAGING: B = 5 ──────────────────────────────────
        # Fade out individual trees, show the average
        self.play(
            *[FadeOut(ts) for ts in tree_surfaces],
            FadeOut(diversity_label),
            run_time=0.8,
        )

        avg5_func = lambda u, v: np.clip(ensemble_function(u, v, 5), 0, Z_MAX)
        avg5_surface = Surface(
            lambda u, v: axes.c2p(u, v, avg5_func(u, v)),
            u_range=[eps, AX_LEN - eps],
            v_range=[eps, AX_LEN - eps],
            resolution=(RES, RES),
            fill_color=ENSEMBLE_BLUE,
            fill_opacity=0.5,
            stroke_color=ENSEMBLE_BLUE,
            stroke_width=0.5,
            stroke_opacity=0.5,
        )

        avg5_label = Text("B = 5 trees averaged: smoother", font_size=20, color=ENSEMBLE_BLUE)
        avg5_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(avg5_label)

        self.play(Create(avg5_surface), FadeIn(avg5_label), run_time=1)
        self.wait(1)

        # ── B = 20 ───────────────────────────────────────────
        self.play(FadeOut(avg5_surface), FadeOut(avg5_label), run_time=0.5)

        avg20_func = lambda u, v: np.clip(ensemble_function(u, v, 20), 0, Z_MAX)
        avg20_surface = Surface(
            lambda u, v: axes.c2p(u, v, avg20_func(u, v)),
            u_range=[eps, AX_LEN - eps],
            v_range=[eps, AX_LEN - eps],
            resolution=(RES, RES),
            fill_color=ENSEMBLE_BLUE,
            fill_opacity=0.5,
            stroke_color=ENSEMBLE_BLUE,
            stroke_width=0.5,
            stroke_opacity=0.5,
        )

        avg20_label = Text("B = 20 trees: even smoother", font_size=20, color=ENSEMBLE_BLUE)
        avg20_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(avg20_label)

        self.play(Create(avg20_surface), FadeIn(avg20_label), run_time=1)
        self.wait(1)

        # ── B = 50 ───────────────────────────────────────────
        self.play(FadeOut(avg20_surface), FadeOut(avg20_label), run_time=0.5)

        avg50_func = lambda u, v: np.clip(ensemble_function(u, v, 50), 0, Z_MAX)
        avg50_surface = Surface(
            lambda u, v: axes.c2p(u, v, avg50_func(u, v)),
            u_range=[eps, AX_LEN - eps],
            v_range=[eps, AX_LEN - eps],
            resolution=(RES, RES),
            fill_color=ENSEMBLE_BLUE,
            fill_opacity=0.55,
            stroke_color=ENSEMBLE_BLUE,
            stroke_width=0.5,
            stroke_opacity=0.6,
        )

        avg50_label = Text("B = 50 trees: approaching the truth",
                          font_size=20, color=ENSEMBLE_BLUE)
        avg50_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(avg50_label)

        self.play(Create(avg50_surface), FadeIn(avg50_label), run_time=1)
        self.wait(1.5)

        # ── SIDE-BY-SIDE: Ensemble vs. Truth ──────────────────
        self.play(FadeOut(avg50_label), run_time=0.3)

        final_label = Text("Gold = truth    Blue = 50-tree forest",
                          font_size=18, color=BLACK)
        final_label.to_corner(UR).shift(DOWN * 0.8)
        self.add_fixed_in_frame_mobjects(final_label)

        # Make true surface more visible
        self.play(
            true_surface.animate.set_fill(opacity=0.5),
            FadeIn(final_label),
            run_time=1,
        )
        self.wait(2)

        # ── VARIANCE FORMULA ──────────────────────────────────
        self.stop_ambient_camera_rotation()

        self.play(FadeOut(final_label), run_time=0.3)

        formula_line1 = Text("Var[forest] = rho * sigma^2 + (1-rho)/B * sigma^2",
                            font_size=20, color=ACCENT)
        formula_line2 = Text("As B grows, only the correlation floor rho * sigma^2 remains",
                            font_size=18, color=ACCENT)
        formula_line3 = Text("Random Forests reduce rho by randomizing features at each split",
                            font_size=18, color=CLASS_GREEN, weight=BOLD)
        formula_group = VGroup(formula_line1, formula_line2, formula_line3).arrange(DOWN, buff=0.15)
        formula_group.to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(formula_group)

        self.play(FadeIn(formula_group, shift=UP * 0.3), run_time=1)
        self.wait(3)

        # ── CLEANUP ───────────────────────────────────────────
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

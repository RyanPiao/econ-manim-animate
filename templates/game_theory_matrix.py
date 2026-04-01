"""Normal-form game with payoff matrix and Nash equilibrium highlight.

Course: Econ 5200/3916
Topic: Game theory, dominant strategies, Nash equilibrium
Date: 2026-04-01

Render: manim render -ql game_theory_matrix.py GameTheoryMatrix
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: game_theory_matrix
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
# Payoffs: PAYOFFS[row][col] = (row_player_payoff, col_player_payoff)
PAYOFFS = [
    [(-1, -1), (-3, 0)],    # Row: Cooperate
    [(0, -3),  (-2, -2)],   # Row: Defect
]
ROW_STRATEGIES = ["Cooperate", "Defect"]
COL_STRATEGIES = ["Cooperate", "Defect"]
ROW_PLAYER = "Player 1"
COL_PLAYER = "Player 2"
# Nash equilibria (0-indexed): list of (row, col) tuples
NASH_CELLS = [(1, 1)]
# --------------------------------


class GameTheoryMatrix(EconScene):
    """2x2 normal-form game with animated best-response and NE highlight.

    Course: Econ 5200/3916
    Topic: Nash equilibrium in normal-form games
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        rows = len(PAYOFFS)
        cols = len(PAYOFFS[0])
        cell_w = 2.2
        cell_h = 1.0
        header_h = 0.8
        header_w = 1.6

        # Title
        title = Tex(
            r"\textbf{Prisoner's Dilemma}", font_size=36, color=BLACK,
        ).to_edge(UP, buff=0.4)
        self.play(Write(title))
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Build the matrix manually for full control over highlighting
        # Grid origin (top-left corner of data cells)
        grid_center = ORIGIN + DOWN * 0.3
        grid_left = grid_center[0] - (cols * cell_w) / 2
        grid_top = grid_center[1] + (rows * cell_h) / 2

        # Draw grid lines
        grid_lines = VGroup()
        # Outer rectangle
        outer = Rectangle(
            width=cols * cell_w + header_w,
            height=rows * cell_h + header_h,
            color=BLACK, stroke_width=2,
        ).move_to(grid_center + LEFT * header_w / 2 + UP * header_h / 2)
        grid_lines.add(outer)

        # Row separators
        for r in range(1, rows):
            y = grid_top - r * cell_h
            line = Line(
                [grid_left - header_w, y, 0],
                [grid_left + cols * cell_w, y, 0],
                color=BLACK, stroke_width=1.5,
            )
            grid_lines.add(line)

        # Column separators
        for c in range(1, cols):
            x = grid_left + c * cell_w
            line = Line(
                [x, grid_top + header_h, 0],
                [x, grid_top - rows * cell_h, 0],
                color=BLACK, stroke_width=1.5,
            )
            grid_lines.add(line)

        # Header / data separator
        h_sep = Line(
            [grid_left - header_w, grid_top, 0],
            [grid_left + cols * cell_w, grid_top, 0],
            color=BLACK, stroke_width=2,
        )
        v_sep = Line(
            [grid_left, grid_top + header_h, 0],
            [grid_left, grid_top - rows * cell_h, 0],
            color=BLACK, stroke_width=2,
        )
        grid_lines.add(h_sep, v_sep)

        self.play(Create(grid_lines), run_time=1)

        # Column headers (Player 2 strategies)
        col_headers = VGroup()
        for c, strat in enumerate(COL_STRATEGIES):
            x = grid_left + c * cell_w + cell_w / 2
            y = grid_top + header_h / 2
            label = Tex(strat, font_size=24, color=BLACK).move_to([x, y, 0])
            col_headers.add(label)

        # Row headers (Player 1 strategies)
        row_headers = VGroup()
        for r, strat in enumerate(ROW_STRATEGIES):
            x = grid_left - header_w / 2
            y = grid_top - r * cell_h - cell_h / 2
            label = Tex(strat, font_size=24, color=BLACK).move_to([x, y, 0])
            row_headers.add(label)

        # Player labels
        p2_label = Tex(
            COL_PLAYER, font_size=22, color=DEMAND_BLUE,
        ).move_to([grid_left + cols * cell_w / 2, grid_top + header_h + 0.3, 0])
        p1_label = Tex(
            ROW_PLAYER, font_size=22, color=SUPPLY_RED,
        ).rotate(90 * DEGREES).move_to([grid_left - header_w - 0.4, grid_top - rows * cell_h / 2, 0])

        self.play(
            *[Write(h) for h in col_headers],
            *[Write(h) for h in row_headers],
            Write(p1_label), Write(p2_label),
        )
        self.wait(0.5)

        # Payoff entries
        payoff_mobs = {}  # (r, c) -> VGroup(row_payoff_tex, col_payoff_tex)
        payoff_anims = []
        for r in range(rows):
            for c in range(cols):
                rp, cp = PAYOFFS[r][c]
                x = grid_left + c * cell_w + cell_w / 2
                y = grid_top - r * cell_h - cell_h / 2
                # Row player payoff in red, col player payoff in blue
                rp_tex = MathTex(
                    str(rp), font_size=28, color=SUPPLY_RED,
                ).move_to([x - 0.35, y, 0])
                comma = MathTex(
                    ",", font_size=28, color=BLACK,
                ).move_to([x, y, 0])
                cp_tex = MathTex(
                    str(cp), font_size=28, color=DEMAND_BLUE,
                ).move_to([x + 0.35, y, 0])
                payoff_mobs[(r, c)] = VGroup(rp_tex, comma, cp_tex)
                payoff_anims.extend([Write(rp_tex), Write(comma), Write(cp_tex)])

        self.play(*payoff_anims, run_time=1.5)
        self.wait(1)

        # --- ANIMATION ---
        # Step 1: Highlight Player 1 (row) best responses
        p1_br_text = Tex(
            r"Player 1 best responses", font_size=26, color=SUPPLY_RED,
        ).to_edge(DOWN, buff=0.8)
        self.play(Write(p1_br_text))

        p1_br_highlights = VGroup()
        for c in range(cols):
            # Find max row-player payoff in column c
            best_rp = max(PAYOFFS[r][c][0] for r in range(rows))
            for r in range(rows):
                if PAYOFFS[r][c][0] == best_rp:
                    # Underline the row-player payoff
                    rp_tex = payoff_mobs[(r, c)][0]
                    underline = Underline(rp_tex, color=SUPPLY_RED, stroke_width=3)
                    p1_br_highlights.add(underline)

        self.play(*[Create(u) for u in p1_br_highlights])
        self.wait(1)

        # Step 2: Highlight Player 2 (col) best responses
        p2_br_text = Tex(
            r"Player 2 best responses", font_size=26, color=DEMAND_BLUE,
        ).next_to(p1_br_text, DOWN, buff=0.2)
        self.play(Write(p2_br_text))

        p2_br_highlights = VGroup()
        for r in range(rows):
            # Find max col-player payoff in row r
            best_cp = max(PAYOFFS[r][c][1] for c in range(cols))
            for c in range(cols):
                if PAYOFFS[r][c][1] == best_cp:
                    cp_tex = payoff_mobs[(r, c)][2]
                    underline = Underline(cp_tex, color=DEMAND_BLUE, stroke_width=3)
                    p2_br_highlights.add(underline)

        self.play(*[Create(u) for u in p2_br_highlights])
        self.wait(1)

        # Step 3: Highlight Nash equilibrium cells
        self.play(FadeOut(p1_br_text), FadeOut(p2_br_text))

        ne_highlights = VGroup()
        for r, c in NASH_CELLS:
            x = grid_left + c * cell_w + cell_w / 2
            y = grid_top - r * cell_h - cell_h / 2
            rect = Rectangle(
                width=cell_w - 0.15, height=cell_h - 0.1,
                color=EQUILIBRIUM_GREEN, stroke_width=4,
                fill_color=EQUILIBRIUM_GREEN, fill_opacity=0.15,
            ).move_to([x, y, 0])
            ne_highlights.add(rect)

        ne_label = Tex(
            r"Nash Equilibrium", font_size=28, color=EQUILIBRIUM_GREEN,
        ).to_edge(DOWN, buff=0.6)

        self.play(
            *[Create(rect) for rect in ne_highlights],
            Write(ne_label),
        )
        self.wait(1)

        # --- CONCLUSION ---
        takeaway = Tex(
            r"Both players defect: individually rational but collectively suboptimal.",
            font_size=24, color=BLACK,
        ).next_to(ne_label, DOWN, buff=0.2)
        self.play(Write(takeaway))
        self.wait(3)

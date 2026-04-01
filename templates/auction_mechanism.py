"""First-price vs second-price auction mechanism comparison.

Course: Econ 5200/3916
Topic: Auction theory, truthful bidding, revenue equivalence
Date: 2026-04-01

Render: manim render -ql auction_mechanism.py AuctionMechanism
"""

from manim import *
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from base_econ_scene import *

config.background_color = WHITE

# ============================================================
# TEMPLATE: auction_mechanism
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
# Private valuations for each bidder
VALUATIONS = [8.0, 6.5, 5.0, 3.5, 7.2]
BIDDER_NAMES = ["A", "B", "C", "D", "E"]

# First-price bid shading: bid = valuation * shade_factor
# (In equilibrium with uniform valuations, shade = (n-1)/n)
SHADE_FACTOR = 0.75

# Visual
VAL_MAX = 10
BAR_WIDTH = 0.6
BIDDER_COLORS = [DEMAND_BLUE, SUPPLY_RED, EQUILIBRIUM_GREEN, SHIFT_ORANGE, POLICY_PURPLE]
# --------------------------------


class AuctionMechanism(EconScene):
    """Compare first-price and second-price sealed-bid auctions.

    Course: Econ 5200/3916
    Topic: Auction mechanisms and incentive compatibility
    Date: 2026-04-01
    """

    def construct(self):
        # --- SETUP ---
        n = len(VALUATIONS)

        # Title
        title = Tex(
            r"\textbf{Auction Mechanisms}", font_size=36, color=BLACK,
        ).to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.wait(0.5)

        # Number line for valuations
        num_line = NumberLine(
            x_range=[0, VAL_MAX, 1],
            length=10,
            color=BLACK,
            include_numbers=True,
            font_size=20,
            label_direction=DOWN,
        ).shift(UP * 1.5)
        num_label = Tex(
            "Value / Bid", font_size=24, color=BLACK,
        ).next_to(num_line, UP, buff=0.3)
        self.play(Create(num_line), Write(num_label))
        self.wait(0.5)

        # --- INITIAL STATE ---
        # Show private valuations as vertical bars
        val_section = Tex(
            r"\textit{Step 1: Private Valuations}", font_size=26, color=DWL_GRAY,
        ).next_to(num_label, UP, buff=0.15)
        self.play(Write(val_section))

        val_bars = VGroup()
        val_labels = VGroup()
        val_dots = VGroup()

        for i in range(n):
            color = BIDDER_COLORS[i % len(BIDDER_COLORS)]
            # Dot on the number line
            pos = num_line.n2p(VALUATIONS[i])
            dot = Dot(pos, color=color, radius=0.12)
            # Label above
            label = MathTex(
                f"v_{{{BIDDER_NAMES[i]}}}", font_size=22, color=color,
            ).next_to(dot, UP, buff=0.15 + i * 0.25)  # stagger vertically
            # Arrow from label to dot
            arrow = Arrow(
                label.get_bottom(), dot.get_top(),
                color=color, stroke_width=1.5, buff=0.05,
                max_tip_length_to_length_ratio=0.3,
            )
            val_dots.add(VGroup(dot, label, arrow))

        self.play(
            LaggedStart(*[FadeIn(d) for d in val_dots], lag_ratio=0.2),
            run_time=2,
        )
        self.wait(1)

        # --- ANIMATION ---
        # === SECOND-PRICE AUCTION ===
        self.play(FadeOut(val_section))
        sp_title = Tex(
            r"\textbf{Second-Price Auction} (Vickrey)",
            font_size=28, color=ACCENT,
        ).next_to(num_label, UP, buff=0.15)
        self.play(Write(sp_title))
        self.wait(0.5)

        # In second-price: bid = valuation (truthful)
        sp_note = Tex(
            r"Dominant strategy: bid $= $ valuation (truthful)",
            font_size=22, color=DWL_GRAY,
        ).shift(DOWN * 0.5)
        self.play(Write(sp_note))
        self.wait(1)

        # Determine winner (highest valuation) and payment (second-highest)
        sorted_indices = sorted(range(n), key=lambda i: VALUATIONS[i], reverse=True)
        winner_idx = sorted_indices[0]
        second_idx = sorted_indices[1]
        sp_payment = VALUATIONS[second_idx]

        # Highlight winner
        winner_color = BIDDER_COLORS[winner_idx % len(BIDDER_COLORS)]
        winner_dot_sp = val_dots[winner_idx][0]
        winner_ring = Circle(radius=0.2, color=EQUILIBRIUM_GREEN, stroke_width=3).move_to(
            winner_dot_sp.get_center()
        )
        winner_text = Tex(
            f"Winner: {BIDDER_NAMES[winner_idx]}",
            font_size=24, color=EQUILIBRIUM_GREEN,
        ).shift(DOWN * 1.2)

        # Payment arrow
        payment_pos = num_line.n2p(sp_payment)
        payment_line = DashedLine(
            payment_pos + UP * 0.5, payment_pos + DOWN * 0.3,
            color=SUPPLY_RED, stroke_width=2,
        )
        payment_text = Tex(
            f"Pays: \\${sp_payment:.1f} (2nd highest bid)",
            font_size=22, color=SUPPLY_RED,
        ).shift(DOWN * 1.7)

        self.play(Create(winner_ring), Write(winner_text))
        self.play(Create(payment_line), Write(payment_text))

        # Surplus calculation
        sp_surplus = VALUATIONS[winner_idx] - sp_payment
        surplus_text_sp = Tex(
            f"Winner surplus: \\${VALUATIONS[winner_idx]:.1f} $-$ \\${sp_payment:.1f} $=$ \\${sp_surplus:.1f}",
            font_size=22, color=EQUILIBRIUM_GREEN,
        ).shift(DOWN * 2.2)
        self.play(Write(surplus_text_sp))
        self.wait(2)

        # Clear second-price visuals
        sp_group = VGroup(
            sp_title, sp_note, winner_ring, winner_text,
            payment_line, payment_text, surplus_text_sp,
        )
        self.play(FadeOut(sp_group))
        self.wait(0.5)

        # === FIRST-PRICE AUCTION ===
        fp_title = Tex(
            r"\textbf{First-Price Auction}",
            font_size=28, color=ACCENT,
        ).next_to(num_label, UP, buff=0.15)
        self.play(Write(fp_title))

        # Show shaded bids
        fp_note = Tex(
            r"Optimal: shade bid below valuation ($b_i < v_i$)",
            font_size=22, color=DWL_GRAY,
        ).shift(DOWN * 0.5)
        self.play(Write(fp_note))
        self.wait(0.5)

        # Compute bids
        bids = [v * SHADE_FACTOR for v in VALUATIONS]

        # Show bid dots (triangles pointing down) below valuation dots
        bid_markers = VGroup()
        for i in range(n):
            color = BIDDER_COLORS[i % len(BIDDER_COLORS)]
            bid_pos = num_line.n2p(bids[i])
            marker = Triangle(color=color, fill_color=color, fill_opacity=0.8).scale(0.12)
            marker.rotate(PI).move_to(bid_pos + DOWN * 0.3)
            bid_label = MathTex(
                f"b_{{{BIDDER_NAMES[i]}}}", font_size=18, color=color,
            ).next_to(marker, DOWN, buff=0.08)
            bid_markers.add(VGroup(marker, bid_label))

        self.play(
            LaggedStart(*[FadeIn(b) for b in bid_markers], lag_ratio=0.15),
            run_time=1.5,
        )
        self.wait(0.5)

        # Determine winner (highest bid) and payment (own bid)
        fp_winner_idx = max(range(n), key=lambda i: bids[i])
        fp_payment = bids[fp_winner_idx]

        # Highlight winner
        winner_bid_marker = bid_markers[fp_winner_idx][0]
        fp_winner_ring = Circle(
            radius=0.2, color=EQUILIBRIUM_GREEN, stroke_width=3,
        ).move_to(winner_bid_marker.get_center())
        fp_winner_text = Tex(
            f"Winner: {BIDDER_NAMES[fp_winner_idx]}",
            font_size=24, color=EQUILIBRIUM_GREEN,
        ).shift(DOWN * 1.5)
        fp_payment_text = Tex(
            f"Pays: \\${fp_payment:.1f} (own bid)",
            font_size=22, color=SUPPLY_RED,
        ).shift(DOWN * 2.0)

        self.play(Create(fp_winner_ring), Write(fp_winner_text))
        self.play(Write(fp_payment_text))

        fp_surplus = VALUATIONS[fp_winner_idx] - fp_payment
        surplus_text_fp = Tex(
            f"Winner surplus: \\${VALUATIONS[fp_winner_idx]:.1f} $-$ \\${fp_payment:.1f} $=$ \\${fp_surplus:.1f}",
            font_size=22, color=EQUILIBRIUM_GREEN,
        ).shift(DOWN * 2.5)
        self.play(Write(surplus_text_fp))
        self.wait(2)

        # --- CONCLUSION ---
        # Clear and show comparison
        self.play(
            FadeOut(fp_title), FadeOut(fp_note),
            FadeOut(fp_winner_ring), FadeOut(fp_winner_text),
            FadeOut(fp_payment_text), FadeOut(surplus_text_fp),
            FadeOut(bid_markers), FadeOut(val_dots),
            FadeOut(num_line), FadeOut(num_label),
        )

        # Summary comparison table
        summary_title = Tex(
            r"\textbf{Revenue Comparison}", font_size=32, color=BLACK,
        ).shift(UP * 1.5)

        sp_rev = Tex(
            f"Second-price revenue: \\${sp_payment:.1f}",
            font_size=26, color=DEMAND_BLUE,
        ).shift(UP * 0.5)
        fp_rev = Tex(
            f"First-price revenue: \\${fp_payment:.1f}",
            font_size=26, color=SUPPLY_RED,
        ).next_to(sp_rev, DOWN, buff=0.3)

        revenue_eq = Tex(
            r"Revenue Equivalence Theorem: expected revenues are equal",
            font_size=24, color=DWL_GRAY,
        ).shift(DOWN * 0.8)
        note = Tex(
            r"(with independent private values and risk-neutral bidders)",
            font_size=20, color=DWL_GRAY,
        ).next_to(revenue_eq, DOWN, buff=0.15)

        takeaway = Tex(
            r"Second-price $\Rightarrow$ truthful bidding; First-price $\Rightarrow$ strategic shading.",
            font_size=24, color=BLACK,
        ).to_edge(DOWN, buff=0.5)

        self.play(Write(summary_title))
        self.play(Write(sp_rev), Write(fp_rev))
        self.play(Write(revenue_eq), Write(note))
        self.play(Write(takeaway))
        self.wait(3)

# /manim-template [name] -- Generate from Pre-Built Templates

## Trigger Phrases
- "use supply demand template", "generate from template"
- "start from [topic] template", "list templates"

## Workflow

1. User names a template (or browse the catalog below)
2. Copy template to `./animations/[project]/scenes/`
3. Customize parameters (intercepts, slopes, colors, labels, equations)
4. Render with `/manim-render`

---

## Template Catalog

### Microeconomics

| Template Name | Description | Key Parameters |
|---------------|-------------|----------------|
| `supply_demand` | Basic S&D with equilibrium | `a_d`, `b_d` (demand), `a_s`, `b_s` (supply) |
| `supply_demand_shift` | S&D with one curve shift | Above + `shift_curve` (S or D), `shift_amount` |
| `consumer_surplus` | S&D with CS/PS shading | Same as `supply_demand` |
| `tax_wedge` | Per-unit tax with incidence + DWL | Above + `tax` (per-unit amount) |
| `indifference_curves` | IC map + budget constraint + optimum | `alpha`, `income`, `p_x`, `p_y`, `utility_type` |
| `edgeworth_box` | Two-consumer exchange economy | `endow_a`, `endow_b`, `alpha_a`, `alpha_b` |
| `ppf` | Production possibilities frontier | `max_x`, `max_y`, `shape` (concave/linear) |

### Macroeconomics

| Template Name | Description | Key Parameters |
|---------------|-------------|----------------|
| `is_lm` | IS-LM with equilibrium | `A`, `c`, `b` (IS), `M`, `k`, `h` (LM) |
| `solow_growth` | Solow diagram (investment, depreciation, steady state) | `s`, `delta`, `alpha`, `n` |
| `phase_diagram` | Generic 2D phase diagram with nullclines + arrows | `dx_dt`, `dy_dt` functions, `x_range`, `y_range` |

### Game Theory

| Template Name | Description | Key Parameters |
|---------------|-------------|----------------|
| `game_theory_matrix` | Normal-form payoff matrix with best-response highlighting | `payoffs` (2x2 or NxM), `player_names`, `strategy_names` |

### Advanced

| Template Name | Description | Key Parameters |
|---------------|-------------|----------------|
| `auction_mechanism` | Ascending/sealed-bid auction with bidder animations | `values`, `auction_type`, `reserve_price` |
| `cobb_douglas_3d` | 3D production/utility surface with isoquants | `alpha`, `A`, rotation angles |

---

## Template Structure

Every template is a self-contained `.py` file with clearly marked customization points:

```python
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN
from manim import *
import numpy as np

# ============================================================
# TEMPLATE: supply_demand
# Customize the parameters below, then render.
# ============================================================

# --- CUSTOMIZABLE PARAMETERS ---
A_D = 10          # Demand intercept
B_D = 1           # Demand slope (positive; curve is P = A_D/B_D - Q/B_D)
A_S = 0           # Supply intercept
B_S = 1           # Supply slope
X_LABEL = "Q"     # Horizontal axis
Y_LABEL = "P"     # Vertical axis
X_MAX = 12        # Axis range
Y_MAX = 12
# --------------------------------


class SupplyDemand(EconScene):
    """Supply and demand with equilibrium."""

    def construct(self):
        axes, labels = self.create_axes(X_LABEL, Y_LABEL, x_range=[0, X_MAX, 2], y_range=[0, Y_MAX, 2])
        self.play(Create(axes), *[Write(l) for l in labels])

        demand = axes.plot(lambda q: (A_D - q) / B_D, x_range=[0, A_D], color=DEMAND_BLUE)
        supply = axes.plot(lambda q: (q - A_S) / B_S, x_range=[0, 10], color=SUPPLY_RED)
        d_lab = MathTex("D", color=DEMAND_BLUE, font_size=32).next_to(demand.get_end(), RIGHT)
        s_lab = MathTex("S", color=SUPPLY_RED, font_size=32).next_to(supply.get_end(), RIGHT)

        self.play(Create(demand), Write(d_lab))
        self.play(Create(supply), Write(s_lab))

        p_star = (A_D - A_S) / (B_D + B_S)
        q_star = A_D - B_D * p_star
        eq = self.mark_equilibrium(axes, q_star, p_star)
        self.play(Create(eq))
        self.wait(2)
```

---

## Customization Guide

### Change Parameters

Edit the constants at the top of the file:

```python
A_D = 15        # Higher demand intercept
B_D = 0.5       # Flatter demand curve
A_S = 2         # Positive supply intercept
```

### Change Labels

```python
X_LABEL = r"L \text{ (labor)}"
Y_LABEL = r"W \text{ (wage)}"
```

### Change Colors

Import additional colors and swap:

```python
from base_econ_scene import POLICY_PURPLE, SHIFT_ORANGE
# Then use POLICY_PURPLE instead of DEMAND_BLUE, etc.
```

### Add Equation Display

Insert after curve creation:

```python
eq_display = MathTex(r"Q_d = 15 - 0.5P", font_size=30, color=DEMAND_BLUE).to_edge(UP)
self.play(Write(eq_display))
```

### Add Surplus Shading

Insert after equilibrium marking:

```python
cs = axes.get_area(
    demand, x_range=[0, q_star],
    bounded_graph=axes.plot(lambda q: p_star, x_range=[0, q_star]),
    color=CS_LIGHT_BLUE, opacity=0.4,
)
self.play(FadeIn(cs))
```

---

## Game Theory Matrix Template

The payoff matrix template is more specialized:

```python
from manim import *

# --- CUSTOMIZABLE ---
PAYOFFS = [
    [(3, 3), (0, 5)],   # Row player: (row_payoff, col_payoff)
    [(5, 0), (1, 1)],
]
ROW_STRATEGIES = ["Cooperate", "Defect"]
COL_STRATEGIES = ["Cooperate", "Defect"]
ROW_PLAYER = "Player 1"
COL_PLAYER = "Player 2"
HIGHLIGHT_NE = [(1, 1)]  # Nash equilibrium cells (row, col) 0-indexed
# ------------------


class GameMatrix(Scene):
    """Normal-form game with Nash equilibrium highlight."""

    def construct(self):
        config.background_color = WHITE
        rows, cols = len(PAYOFFS), len(PAYOFFS[0])

        table_data = []
        for r in range(rows):
            row = []
            for c in range(cols):
                rp, cp = PAYOFFS[r][c]
                row.append(MathTex(f"({rp},{cp})", font_size=28, color=BLACK))
            table_data.append(row)

        table = MobjectTable(
            table_data,
            row_labels=[Tex(s, font_size=26, color=BLACK) for s in ROW_STRATEGIES],
            col_labels=[Tex(s, font_size=26, color=BLACK) for s in COL_STRATEGIES],
            top_left_entry=Tex(f"{ROW_PLAYER} \\\\ {COL_PLAYER}", font_size=20, color=BLACK),
            include_outer_lines=True,
            line_config={"color": BLACK},
        )

        self.play(Create(table))
        self.wait(1)

        # Highlight Nash equilibria
        for r, c in HIGHLIGHT_NE:
            cell = table.get_entries((r + 2, c + 2))  # offset for labels
            highlight = SurroundingRectangle(cell, color=EQUILIBRIUM_GREEN, buff=0.1)
            ne_label = Tex("NE", font_size=20, color=EQUILIBRIUM_GREEN).next_to(highlight, UR, buff=0.05)
            self.play(Create(highlight), Write(ne_label))

        self.wait(2)
```

---

## Usage Flow

```
User: /manim-template supply_demand_shift

Claude:
1. Generates scene file from template with default parameters
2. Saves to ./animations/[project]/scenes/scene_supply_demand_shift.py
3. Asks: "Customize parameters? Default: demand shifts right by 3 units."
4. User adjusts or approves
5. Claude suggests: "Render with: manim render -ql scene_supply_demand_shift.py SupplyDemandShift"
```

## Tips

- Templates are starting points -- always customize for the specific lecture context.
- Rename the class to match the lecture topic (e.g., `IncomeShockDemand` not just `SupplyDemandShift`).
- Update the docstring with the correct course, topic, and date.
- Parameters at the top of the file make it easy to re-use the same template with different numbers.

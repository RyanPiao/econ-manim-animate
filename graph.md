# /manim-graph [type] -- Economic Graph Animations

## Trigger Phrases
- "graph supply and demand", "plot IS-LM", "draw indifference curves"
- "create PPF", "Phillips curve", "Laffer curve", "Lorenz curve"

## Workflow

1. Identify graph type from user request
2. Set up axes with appropriate ranges and LaTeX labels
3. Plot curves with correct colors
4. Mark equilibrium / key points
5. Shade regions if applicable (surplus, DWL)
6. Add equation labels
7. Save to `./animations/[project]/scenes/scene_[type].py`

---

## Standard Axes Configuration

All economics graphs use positive-quadrant axes with LaTeX labels:

```python
from base_econ_scene import EconScene, SUPPLY_RED, DEMAND_BLUE, EQUILIBRIUM_GREEN
from manim import *

# Standard axes pattern
axes = Axes(
    x_range=[0, 12, 2],
    y_range=[0, 12, 2],
    x_length=6,
    y_length=5,
    axis_config={
        "color": BLACK,
        "include_numbers": True,
        "font_size": 24,
    },
    tips=True,
)
x_label = axes.get_x_axis_label(MathTex("Q"), edge=DOWN, direction=DOWN)
y_label = axes.get_y_axis_label(MathTex("P"), edge=LEFT, direction=LEFT)
```

## Equilibrium Marking Pattern

```python
def mark_equilibrium(axes, q_star, p_star):
    """Dot + dashed lines + coordinate labels at equilibrium."""
    point = axes.c2p(q_star, p_star)
    dot = Dot(point, color=EQUILIBRIUM_GREEN, radius=0.08)

    h_dash = DashedLine(
        axes.c2p(0, p_star), point, color=EQUILIBRIUM_GREEN, stroke_width=1.5
    )
    v_dash = DashedLine(
        axes.c2p(q_star, 0), point, color=EQUILIBRIUM_GREEN, stroke_width=1.5
    )

    q_label = MathTex(f"Q^*={q_star:.1f}", font_size=28, color=BLACK).next_to(
        axes.c2p(q_star, 0), DOWN, buff=0.2
    )
    p_label = MathTex(f"P^*={p_star:.1f}", font_size=28, color=BLACK).next_to(
        axes.c2p(0, p_star), LEFT, buff=0.2
    )
    return VGroup(dot, h_dash, v_dash, q_label, p_label)
```

---

## Graph Types

### 1. Supply and Demand

Parameters: `a_d` (demand intercept), `b_d` (demand slope), `a_s` (supply intercept), `b_s` (supply slope)

```python
class SupplyDemand(EconScene):
    """Basic supply and demand with equilibrium.

    Course: Econ 5200/3916
    Topic: Market equilibrium
    """

    def construct(self):
        # --- SETUP ---
        a_d, b_d = 10, 1      # Qd = a_d - b_d * P  =>  P = a_d/b_d - Q/b_d
        a_s, b_s = 0, 1       # Qs = a_s + b_s * P  =>  P = (Q - a_s)/b_s

        axes, labels = self.create_axes("Q", "P", x_range=[0, 12, 2], y_range=[0, 12, 2])
        self.play(Create(axes), *[Write(l) for l in labels])

        # --- INITIAL STATE ---
        demand = axes.plot(lambda q: (a_d - q) / b_d, x_range=[0, 10], color=DEMAND_BLUE)
        supply = axes.plot(lambda q: (q - a_s) / b_s, x_range=[0, 10], color=SUPPLY_RED)

        d_label = MathTex("D", color=DEMAND_BLUE, font_size=32).next_to(demand.get_end(), RIGHT)
        s_label = MathTex("S", color=SUPPLY_RED, font_size=32).next_to(supply.get_end(), RIGHT)

        self.play(Create(demand), Write(d_label))
        self.play(Create(supply), Write(s_label))

        # Equilibrium: solve a_d - b_d*P = a_s + b_s*P
        p_star = (a_d - a_s) / (b_d + b_s)
        q_star = a_d - b_d * p_star

        eq_group = self.mark_equilibrium(axes, q_star, p_star)
        self.play(Create(eq_group))

        # --- CONCLUSION ---
        eq_text = MathTex(
            r"P^* = ", f"{p_star:.1f}", r", \quad Q^* = ", f"{q_star:.1f}",
            font_size=30, color=BLACK
        ).to_edge(UP)
        self.play(Write(eq_text))
        self.wait(2)
```

### 2. IS-LM

Parameters: `A` (autonomous spending), `c` (MPC), `b` (interest sensitivity of investment), `M` (money supply), `k` (income sensitivity of money demand), `h` (interest sensitivity of money demand)

```python
class ISLM(EconScene):
    """IS-LM model with equilibrium.

    Course: Econ 5200
    Topic: Goods market and money market equilibrium
    """

    def construct(self):
        # --- SETUP ---
        # IS: r = (A/b) - Y/(b * multiplier)  where multiplier = 1/(1-c)
        # LM: r = (k/h)*Y - M/h
        A, c, b = 200, 0.8, 50    # IS parameters
        M, k, h = 500, 0.5, 100   # LM parameters
        mult = 1 / (1 - c)

        axes, labels = self.create_axes(
            "Y", "r",
            x_range=[0, 1200, 200], y_range=[0, 10, 2],
            x_length=7, y_length=5,
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # --- INITIAL STATE ---
        is_curve = axes.plot(
            lambda y: (A / b) - y / (b * mult),
            x_range=[0, 1000], color=DEMAND_BLUE,
        )
        lm_curve = axes.plot(
            lambda y: (k / h) * y - M / h,
            x_range=[0, 1000], color=SUPPLY_RED,
        )

        is_label = MathTex("IS", color=DEMAND_BLUE, font_size=32).next_to(is_curve.get_end(), DOWN)
        lm_label = MathTex("LM", color=SUPPLY_RED, font_size=32).next_to(lm_curve.get_end(), UP)

        self.play(Create(is_curve), Write(is_label))
        self.play(Create(lm_curve), Write(lm_label))

        # Equilibrium: solve IS = LM
        Y_star = (A / b + M / h) / (1 / (b * mult) + k / h)
        r_star = (k / h) * Y_star - M / h

        eq_group = self.mark_equilibrium(axes, Y_star, r_star)
        self.play(Create(eq_group))
        self.wait(2)
```

### 3. Indifference Curves with Budget Constraint

Utility function types: Cobb-Douglas, CES, perfect complements, perfect substitutes.

```python
class IndifferenceCurves(EconScene):
    """Indifference curves with budget constraint — Cobb-Douglas.

    Course: Econ 3916
    Topic: Consumer choice
    """

    def construct(self):
        # --- SETUP ---
        alpha = 0.5
        income, p_x, p_y = 100, 10, 10

        axes, labels = self.create_axes(
            "x", "y", x_range=[0, 12, 2], y_range=[0, 12, 2]
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # --- INITIAL STATE ---
        # Budget constraint: p_x * x + p_y * y = income
        budget = axes.plot(
            lambda x: (income - p_x * x) / p_y,
            x_range=[0, income / p_x], color=BLACK, stroke_width=3,
        )
        b_label = Tex("Budget", font_size=28, color=BLACK).next_to(budget, RIGHT)
        self.play(Create(budget), Write(b_label))

        # Indifference curves: U = x^alpha * y^(1-alpha)
        # y = (U / x^alpha)^(1/(1-alpha))
        utility_levels = [3.0, 5.0, 7.0]
        ic_colors = [DEMAND_BLUE, DEMAND_BLUE, DEMAND_BLUE]

        for u_bar, col in zip(utility_levels, ic_colors):
            ic = axes.plot(
                lambda x, u=u_bar: (u / max(x, 0.01) ** alpha) ** (1 / (1 - alpha)),
                x_range=[0.3, 11], color=col, stroke_width=2,
            )
            ic_label = MathTex(f"U={u_bar:.0f}", font_size=24, color=col).next_to(
                ic.get_end(), RIGHT, buff=0.1
            )
            self.play(Create(ic), Write(ic_label), run_time=0.6)

        # Optimal bundle: x* = alpha * income / p_x
        x_star = alpha * income / p_x
        y_star = (1 - alpha) * income / p_y
        opt_dot = Dot(axes.c2p(x_star, y_star), color=EQUILIBRIUM_GREEN, radius=0.08)
        opt_label = MathTex(
            f"({x_star:.0f}, {y_star:.0f})", font_size=26, color=EQUILIBRIUM_GREEN
        ).next_to(opt_dot, UR, buff=0.15)
        self.play(Create(opt_dot), Write(opt_label))
        self.wait(2)
```

**Variants:**

- **Perfect substitutes:** Straight-line ICs: `y = U/a - (a/b)*x`
- **Perfect complements:** L-shaped ICs at `min(ax, by) = U`
- **CES:** `(alpha * x^rho + (1-alpha) * y^rho)^(1/rho) = U`

### 4. Production Possibilities Frontier (PPF)

```python
class PPF(EconScene):
    """Production Possibilities Frontier — concave.

    Course: Econ 3916
    Topic: Opportunity cost and efficiency
    """

    def construct(self):
        # --- SETUP ---
        axes, labels = self.create_axes(
            r"\text{Good } X", r"\text{Good } Y",
            x_range=[0, 12, 2], y_range=[0, 12, 2],
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # --- INITIAL STATE ---
        # Concave PPF: y = sqrt(100 - x^2) scaled
        ppf = axes.plot(
            lambda x: 10 * np.sqrt(1 - (x / 10) ** 2),
            x_range=[0, 10], color=SUPPLY_RED, stroke_width=3,
        )
        ppf_label = Tex("PPF", font_size=28, color=SUPPLY_RED).next_to(ppf, UR)
        self.play(Create(ppf), Write(ppf_label))

        # Efficient point
        x_e, y_e = 6, 10 * np.sqrt(1 - (6 / 10) ** 2)
        eff_dot = Dot(axes.c2p(x_e, y_e), color=EQUILIBRIUM_GREEN, radius=0.08)
        eff_label = Tex("Efficient", font_size=24, color=EQUILIBRIUM_GREEN).next_to(eff_dot, UR)

        # Inefficient point (inside)
        ineff_dot = Dot(axes.c2p(4, 4), color=DWL_GRAY, radius=0.08)
        ineff_label = Tex("Inefficient", font_size=24, color=DWL_GRAY).next_to(ineff_dot, DR)

        self.play(Create(eff_dot), Write(eff_label))
        self.play(Create(ineff_dot), Write(ineff_label))
        self.wait(2)
```

For a **linear PPF**, replace the plot with: `lambda x: a - (a/b) * x`

### 5. Phillips Curve

```python
class PhillipsCurve(EconScene):
    """Short-run Phillips Curve.

    Course: Econ 5200
    Topic: Inflation-unemployment tradeoff
    """

    def construct(self):
        axes, labels = self.create_axes(
            r"\text{Unemployment } (u)", r"\text{Inflation } (\pi)",
            x_range=[0, 12, 2], y_range=[-2, 10, 2],
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # pi = pi_e - beta(u - u_n) => pi = pi_e - beta*u + beta*u_n
        pi_e, beta, u_n = 3, 1, 5
        srpc = axes.plot(
            lambda u: pi_e - beta * (u - u_n),
            x_range=[0, 10], color=DEMAND_BLUE, stroke_width=3,
        )
        srpc_label = MathTex(r"\text{SRPC}", font_size=28, color=DEMAND_BLUE).next_to(srpc.get_end(), RIGHT)

        # Long-run Phillips Curve (vertical at u_n)
        lrpc = axes.plot_line_graph(
            x_values=[u_n, u_n], y_values=[-1, 9],
            line_color=SUPPLY_RED, stroke_width=2,
            add_vertex_dots=False,
        )
        lrpc_label = MathTex(r"\text{LRPC}", font_size=28, color=SUPPLY_RED).next_to(
            axes.c2p(u_n, 9), RIGHT
        )

        self.play(Create(srpc), Write(srpc_label))
        self.play(Create(lrpc), Write(lrpc_label))
        self.wait(2)
```

### 6. Laffer Curve

```python
class LafferCurve(EconScene):
    """Laffer Curve — tax revenue vs. tax rate."""

    def construct(self):
        axes, labels = self.create_axes(
            r"\text{Tax Rate } (t)", r"\text{Revenue } (R)",
            x_range=[0, 1.1, 0.2], y_range=[0, 30, 5],
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # R(t) = t * B * (1 - t)  parabola
        B = 100
        laffer = axes.plot(
            lambda t: t * B * (1 - t), x_range=[0, 1], color=POLICY_PURPLE, stroke_width=3,
        )
        self.play(Create(laffer))

        # Revenue-maximizing rate
        t_star = 0.5
        r_max = t_star * B * (1 - t_star)
        peak = Dot(axes.c2p(t_star, r_max), color=EQUILIBRIUM_GREEN, radius=0.08)
        peak_label = MathTex(r"t^* = 0.5", font_size=28, color=EQUILIBRIUM_GREEN).next_to(peak, UP)
        self.play(Create(peak), Write(peak_label))
        self.wait(2)
```

### 7. Lorenz Curve

```python
class LorenzCurve(EconScene):
    """Lorenz Curve with Gini coefficient shading."""

    def construct(self):
        axes, labels = self.create_axes(
            r"\text{Cumul. Pop. Share}", r"\text{Cumul. Income Share}",
            x_range=[0, 1.1, 0.2], y_range=[0, 1.1, 0.2],
        )
        self.play(Create(axes), *[Write(l) for l in labels])

        # 45-degree line (perfect equality)
        equality = axes.plot(lambda x: x, x_range=[0, 1], color=DWL_GRAY, stroke_width=2)
        eq_label = Tex("Perfect Equality", font_size=22, color=DWL_GRAY).next_to(
            equality.get_end(), UR, buff=0.1
        )
        self.play(Create(equality), Write(eq_label))

        # Lorenz curve: L(x) = x^alpha (alpha > 1 => inequality)
        alpha = 2.0
        lorenz = axes.plot(
            lambda x: x ** alpha, x_range=[0, 1], color=DEMAND_BLUE, stroke_width=3,
        )
        l_label = Tex("Lorenz Curve", font_size=22, color=DEMAND_BLUE).next_to(lorenz, DR)
        self.play(Create(lorenz), Write(l_label))

        # Shade Gini area (between equality line and Lorenz curve)
        gini_area = axes.get_area(
            equality, bounded_graph=lorenz, x_range=[0, 1],
            color=CS_LIGHT_BLUE, opacity=0.4,
        )
        gini_label = Tex("Gini Area", font_size=24, color=DEMAND_BLUE).move_to(
            axes.c2p(0.35, 0.25)
        )
        self.play(FadeIn(gini_area), Write(gini_label))
        self.wait(2)
```

---

## Area Shading for Surplus and DWL

```python
# Consumer surplus: area between demand curve and price, from 0 to q_star
cs_area = axes.get_area(
    demand, x_range=[0, q_star],
    bounded_graph=axes.plot(lambda q: p_star, x_range=[0, q_star], color=BLACK),
    color=CS_LIGHT_BLUE, opacity=0.4,
)

# Producer surplus: area between price and supply curve, from 0 to q_star
ps_area = axes.get_area(
    axes.plot(lambda q: p_star, x_range=[0, q_star], color=BLACK),
    bounded_graph=supply,
    x_range=[0, q_star],
    color=PS_LIGHT_RED, opacity=0.4,
)

# Deadweight loss triangle (e.g., after tax)
dwl = Polygon(
    axes.c2p(q_tax, p_buyer),
    axes.c2p(q_star, p_star),
    axes.c2p(q_tax, p_seller),
    color=DWL_GRAY, fill_opacity=0.5, stroke_width=0,
)
```

## Tips

- Always `from manim import *` plus `from base_econ_scene import ...`
- Use `font_size=28` for curve labels, `font_size=24` for annotations
- Place labels with `.next_to()` to avoid overlap
- For inverse demand/supply, plot P as function of Q (standard econ orientation)
- `x_range` on `axes.plot()` clips the curve to visible domain

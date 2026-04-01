# LaTeX Equations — MathTex, Tex, TransformMatchingTex

## MathTex — Math Mode

Renders LaTeX in math mode. All content is treated as math.

```python
eq = MathTex(r"Q_d = a - bP")
eq = MathTex(r"Q_d = a - bP", color="#1a1a1a", font_size=28)
```

### Substrings for Selective Coloring

Split the LaTeX into separate string arguments. Each becomes an addressable submobject.

```python
eq = MathTex(r"Q_d", r"=", r"a - b", r"P")
eq[0].set_color("#3b82f6")   # Q_d in blue
eq[3].set_color("#ef4444")   # P in red

# Or use set_color_by_tex
eq = MathTex(r"Q_d", r"=", r"a - bP")
eq.set_color_by_tex("Q_d", "#3b82f6")
eq.set_color_by_tex("P", "#ef4444")
```

**Important:** `set_color_by_tex` searches for substrings within each TeX group. If "P" appears in multiple groups, all matches get colored. Use explicit indexing for precision.

### Multi-line Equations (aligned)

```python
eq = MathTex(
    r"Q_d &= a - bP \\",
    r"Q_s &= c + dP \\",
    r"Q_d &= Q_s",
    font_size=26,
    color="#1a1a1a",
)
```

## Tex — Text Mode

Renders LaTeX in text mode. Use for mixed text and math.

```python
label = Tex(r"Consumer Surplus", color="#3b82f6", font_size=22)
mixed = Tex(r"At price $P^*$, quantity is $Q^*$", color="#1a1a1a")
```

## TransformMatchingTex — Equation Morphing

Matches substrings between old and new equations and smoothly morphs them.

```python
eq1 = MathTex(r"Q_d", r"=", r"a", r"-", r"b", r"P")
eq2 = MathTex(r"Q_d", r"=", r"a", r"-", r"b", r"(P", r"+", r"t)")

self.play(Write(eq1))
self.wait()
self.play(TransformMatchingTex(eq1, eq2))
```

**Key rules:**
- Matching substrings morph into each other
- New substrings fade in
- Removed substrings fade out
- Split LaTeX carefully so corresponding parts match

### Equation Morphing Example: Adding a Tax

```python
eq_before = MathTex(r"P_s", r"=", r"c + dQ")
eq_after = MathTex(r"P_s", r"=", r"c + dQ", r"+ t")

eq_before.to_edge(UP)
eq_after.to_edge(UP)

self.play(Write(eq_before))
self.wait()
self.play(TransformMatchingTex(eq_before, eq_after))
```

## Common Economics Equations

### Microeconomics

```python
# Demand
MathTex(r"Q_d = a - bP")
MathTex(r"P = \frac{a}{b} - \frac{1}{b}Q_d")  # inverse demand

# Supply
MathTex(r"Q_s = c + dP")
MathTex(r"P = -\frac{c}{d} + \frac{1}{d}Q_s")  # inverse supply

# Equilibrium
MathTex(r"Q_d = Q_s")
MathTex(r"P^* = \frac{a - c}{b + d}")
MathTex(r"Q^* = \frac{ad + bc}{b + d}")

# Elasticity
MathTex(r"\varepsilon_d = \frac{\partial Q}{\partial P} \cdot \frac{P}{Q}")
MathTex(r"\varepsilon_d = \frac{\% \Delta Q_d}{\% \Delta P}")

# Utility
MathTex(r"U(x, y) = x^\alpha y^{1-\alpha}")
MathTex(r"U(x, y) = \alpha \ln x + (1-\alpha) \ln y")

# Budget constraint
MathTex(r"p_x x + p_y y = m")
MathTex(r"y = \frac{m}{p_y} - \frac{p_x}{p_y} x")

# MRS
MathTex(r"MRS = \frac{MU_x}{MU_y} = \frac{p_x}{p_y}")

# Profit
MathTex(r"\pi = TR - TC")
MathTex(r"\pi = P \cdot Q - C(Q)")

# Marginal conditions
MathTex(r"MR = MC")
MathTex(r"P = MC")  # competitive
```

### Welfare Economics

```python
# Consumer surplus
MathTex(r"CS = \int_0^{Q^*} [P_d(Q) - P^*] \, dQ")

# Producer surplus
MathTex(r"PS = \int_0^{Q^*} [P^* - P_s(Q)] \, dQ")

# Total surplus
MathTex(r"TS = CS + PS")

# Deadweight loss
MathTex(r"DWL = \frac{1}{2} \cdot t \cdot \Delta Q")

# Tax revenue
MathTex(r"T = t \cdot Q_t")
```

### Macroeconomics / IS-LM

```python
# IS curve
MathTex(r"Y = C(Y - T) + I(r) + G")
MathTex(r"Y = \frac{1}{1 - c_1} (c_0 - c_1 T + I(r) + G)")

# LM curve
MathTex(r"\frac{M}{P} = L(Y, r)")
MathTex(r"\frac{M}{P} = d_1 Y - d_2 r")

# AD-AS
MathTex(r"Y = Y^* + \alpha (P - P^e)")  # SRAS
MathTex(r"Y = Y^*")  # LRAS

# Phillips curve
MathTex(r"\pi = \pi^e - \beta (u - u^*) + v")
```

### Growth Models

```python
# Solow fundamental equation
MathTex(r"\dot{k} = sf(k) - \delta k")
MathTex(r"\dot{k} = sAk^\alpha - \delta k")

# Steady state
MathTex(r"k^* = \left(\frac{sA}{\delta}\right)^{\frac{1}{1-\alpha}}")

# Production function
MathTex(r"Y = AK^\alpha L^{1-\alpha}")
MathTex(r"y = Ak^\alpha")  # per capita

# Golden rule
MathTex(r"f'(k^{GR}) = \delta")
MathTex(r"\alpha A (k^{GR})^{\alpha - 1} = \delta")
```

### Game Theory

```python
# Expected payoff
MathTex(r"E[\pi_i] = \sum_j p_j \cdot u_i(s_i, s_j)")

# Nash equilibrium condition
MathTex(r"u_i(s_i^*, s_{-i}^*) \geq u_i(s_i, s_{-i}^*) \quad \forall s_i")

# Best response
MathTex(r"BR_i(s_{-i}) = \arg\max_{s_i} u_i(s_i, s_{-i})")

# Mixed strategy
MathTex(r"\sigma_i^* \in \Delta(S_i)")
```

## Positioning

```python
eq.to_edge(UP, buff=0.5)           # top of screen
eq.to_edge(DOWN)                    # bottom
eq.to_corner(UL)                    # upper-left
eq.next_to(axes, UP, buff=0.5)     # above axes
eq.next_to(mob, RIGHT, buff=0.3)   # right of another mob
eq.move_to(axes.c2p(5, 8))        # at specific graph coordinates
eq.shift(RIGHT * 2)                # relative shift
```

## Font Size Guide

| Context | font_size | Example |
|---------|-----------|---------|
| Title equation | 36-42 | Main equation being derived |
| Standard equation | 28-32 | Equations in the scene |
| Axis labels | 20-24 | P, Q, Y, r |
| Tick labels | 18-20 | Specific values |
| Small annotations | 16-18 | Footnotes, conditions |

## Common Patterns

### Equation Reveal with Highlight

```python
eq = MathTex(r"P^*", r"=", r"\frac{a-c}{b+d}", color="#1a1a1a", font_size=30)
eq.to_edge(UP)

self.play(Write(eq), run_time=1.5)
self.play(Indicate(eq[2], color="#10b981"))  # highlight the solution
```

### Step-by-Step Derivation

```python
step1 = MathTex(r"Q_d = Q_s", color="#1a1a1a")
step2 = MathTex(r"a - bP = c + dP", color="#1a1a1a")
step3 = MathTex(r"a - c = (b+d)P", color="#1a1a1a")
step4 = MathTex(r"P^* = \frac{a-c}{b+d}", color="#1a1a1a")

steps = VGroup(step1, step2, step3, step4).arrange(DOWN, buff=0.4)
steps.to_edge(RIGHT)

for step in steps:
    self.play(Write(step))
    self.wait(0.5)
```

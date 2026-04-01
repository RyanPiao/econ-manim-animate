# Coordinate Systems — Axes, plot(), get_area(), c2p()

## Axes Constructor

```python
axes = Axes(
    x_range=[x_min, x_max, x_step],  # [start, end, step]
    y_range=[y_min, y_max, y_step],
    x_length=6,                        # screen units wide
    y_length=5,                        # screen units tall
    axis_config={
        "color": "#1a1a1a",
        "stroke_width": 1.5,
        "include_numbers": False,       # default False
        "include_ticks": True,
        "tick_size": 0.05,
        "font_size": 20,
    },
    x_axis_config={},                   # overrides for x only
    y_axis_config={},                   # overrides for y only
    tips=True,                          # arrow tips on axes
)
```

### Axis Labels

```python
x_label = axes.get_x_axis_label("Q", direction=DOWN)
y_label = axes.get_y_axis_label("P", direction=LEFT)

# MathTex labels
x_label = axes.get_x_axis_label(MathTex(r"Q", color="#1a1a1a"), direction=DOWN)
```

## Economics Axes Setup

```python
# Standard supply/demand
axes = Axes(
    x_range=[0, 10, 2],
    y_range=[0, 10, 2],
    x_length=6, y_length=5,
    axis_config={"color": "#1a1a1a", "stroke_width": 1.5},
    tips=True,
)

# IS-LM (Y on x, r on y)
axes = Axes(
    x_range=[0, 20, 5],
    y_range=[0, 0.15, 0.03],
    x_length=6, y_length=5,
    axis_config={"color": "#1a1a1a"},
    y_axis_config={"numbers_to_include": [0.03, 0.06, 0.09, 0.12]},
)

# Production function (K on x, Y on y)
axes = Axes(
    x_range=[0, 100, 20],
    y_range=[0, 50, 10],
    x_length=7, y_length=5,
    axis_config={"color": "#1a1a1a", "include_numbers": True},
)
```

## axes.plot() — Primary Curve Drawing

```python
# Basic usage
curve = axes.plot(
    lambda x: 10 - x,       # function Q -> P (or any f)
    x_range=[0, 10],        # optional: restrict domain
    color="#3b82f6",         # color
    stroke_width=3,
)

# Supply and demand example
demand = axes.plot(lambda q: 8 - 0.8 * q, x_range=[0, 10], color="#3b82f6")
supply = axes.plot(lambda q: 1 + 0.7 * q, x_range=[0, 10], color="#ef4444")

# Curved (concave production function)
prod_func = axes.plot(lambda k: 10 * k**0.5, x_range=[0.1, 100], color="#10b981")

# Use discontinuous_threshold for piecewise
curve = axes.plot(
    lambda x: 1/x if x > 0 else 0,
    x_range=[0.1, 10],
    discontinuities=[0],
    color="#8b5cf6",
)
```

## axes.plot_line_graph() — Discrete Data

```python
graph = axes.plot_line_graph(
    x_values=[1, 2, 3, 4, 5],
    y_values=[2, 4, 3, 7, 5],
    line_color="#3b82f6",
    vertex_dot_radius=0.05,
    vertex_dot_style={"fill_color": "#3b82f6"},
    stroke_width=2,
)
# graph["line_graph"], graph["vertex_dots"]
```

## Coordinate Conversion — c2p() and p2c()

**Critical for positioning labels, dots, and dashed lines.**

```python
# coords_to_point / c2p — graph coordinates to screen point
point = axes.c2p(5, 4)          # returns np.array in screen coords
dot = Dot(axes.c2p(5, 4))       # dot at (Q=5, P=4)

# point_to_coords / p2c — screen point to graph coordinates
x, y = axes.p2c(some_point)

# Getting a point ON a curve at a given x
x_val = 4
y_val = 8 - 0.8 * x_val  # compute from your function
eq_point = axes.c2p(x_val, y_val)

# OR use input_to_graph_point
eq_point = axes.input_to_graph_point(x=4, graph=demand)
```

## get_area() — Surplus Shading

```python
# Area under a curve
area = axes.get_area(
    graph=demand,
    x_range=[0, 5],          # x bounds
    color="#93c5fd",          # fill color
    opacity=0.3,
)

# Area BETWEEN two curves (consumer surplus)
cs_area = axes.get_area(
    graph=demand,
    x_range=[0, q_eq],
    bounded_graph=price_line,  # lower bound curve
    color="#93c5fd",
    opacity=0.3,
)

# Producer surplus
ps_area = axes.get_area(
    graph=price_line,
    x_range=[0, q_eq],
    bounded_graph=supply,
    color="#fca5a5",
    opacity=0.3,
)
```

### Surplus with Polygon (more control)

```python
# When get_area doesn't give exact shape needed
q_eq, p_eq = 4.67, 4.27

cs_triangle = Polygon(
    axes.c2p(0, p_eq),       # left at equilibrium price
    axes.c2p(0, 8),          # demand intercept
    axes.c2p(q_eq, p_eq),    # equilibrium point
    fill_color="#93c5fd",
    fill_opacity=0.3,
    stroke_width=0,
)
```

## Dashed Equilibrium Lines

```python
q_eq, p_eq = 4.67, 4.27

# Horizontal dashed line from y-axis to equilibrium
h_dash = DashedLine(
    axes.c2p(0, p_eq),
    axes.c2p(q_eq, p_eq),
    color="#10b981",
    stroke_width=2,
    dash_length=0.1,
)

# Vertical dashed line from x-axis to equilibrium
v_dash = DashedLine(
    axes.c2p(q_eq, 0),
    axes.c2p(q_eq, p_eq),
    color="#10b981",
    stroke_width=2,
    dash_length=0.1,
)

# Equilibrium dot
eq_dot = Dot(axes.c2p(q_eq, p_eq), color="#10b981", radius=0.08)
```

## get_lines_to_point()

```python
# Creates both horizontal and vertical dashed lines to a point
lines = axes.get_lines_to_point(axes.c2p(q_eq, p_eq))
lines.set_color("#10b981")
lines.set_stroke(width=2)
```

## Tick Labels and Custom Marks

```python
# Add specific value labels on axes
q_label = MathTex(r"Q^*", color="#1a1a1a", font_size=20)
q_label.next_to(axes.c2p(q_eq, 0), DOWN, buff=0.2)

p_label = MathTex(r"P^*", color="#1a1a1a", font_size=20)
p_label.next_to(axes.c2p(0, p_eq), LEFT, buff=0.2)
```

## NumberLine

```python
number_line = NumberLine(
    x_range=[0, 10, 1],
    length=8,
    include_numbers=True,
    include_tip=True,
)
```

## NumberPlane (grid background)

```python
plane = NumberPlane(
    x_range=[-5, 5],
    y_range=[-5, 5],
    background_line_style={"stroke_opacity": 0.3},
)
```

## ThreeDAxes

```python
class ThreeDEcon(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(
            x_range=[0, 5], y_range=[0, 5], z_range=[0, 10],
        )
        surface = Surface(
            lambda u, v: axes.c2p(u, v, u**0.5 * v**0.5),
            u_range=[0.1, 5], v_range=[0.1, 5],
            resolution=(20, 20),
        )
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        self.play(Create(axes), Create(surface))
```

## Common Pattern: Full Supply/Demand Setup

```python
# Axes
axes = Axes(
    x_range=[0, 10, 2], y_range=[0, 10, 2],
    x_length=6, y_length=5,
    axis_config={"color": "#1a1a1a", "stroke_width": 1.5},
    tips=True,
)
x_lab = axes.get_x_axis_label("Q", direction=DOWN).set_color("#1a1a1a")
y_lab = axes.get_y_axis_label("P", direction=LEFT).set_color("#1a1a1a")

# Curves
demand = axes.plot(lambda q: 8 - 0.8*q, x_range=[0, 10], color="#3b82f6")
supply = axes.plot(lambda q: 1 + 0.7*q, x_range=[0, 10], color="#ef4444")

d_label = Text("D", font_size=20, color="#3b82f6").next_to(demand, RIGHT)
s_label = Text("S", font_size=20, color="#ef4444").next_to(supply, RIGHT)

# Equilibrium
q_eq = 7 / 1.5  # solve 8 - 0.8q = 1 + 0.7q
p_eq = 8 - 0.8 * q_eq
eq_dot = Dot(axes.c2p(q_eq, p_eq), color="#10b981", radius=0.08)

self.play(Create(axes), Write(x_lab), Write(y_lab))
self.play(Create(demand), Create(supply), Write(d_label), Write(s_label))
self.play(FadeIn(eq_dot))
```

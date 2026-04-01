# Updaters and Dynamics — ValueTracker, always_redraw, add_updater

## ValueTracker

A mobject that holds a single float value. Not visible on screen. Used to drive dynamic animations.

```python
tracker = ValueTracker(initial_value)
tracker.get_value()              # read current value
tracker.set_value(new_value)     # set instantly
tracker.animate.set_value(5)     # animate to new value
tracker.increment_value(delta)   # add delta instantly
```

### Basic ValueTracker Animation

```python
t = ValueTracker(0)

# Animate the tracker from 0 to 5 over 3 seconds
self.play(t.animate.set_value(5), run_time=3, rate_func=linear)
```

## always_redraw() — Rebuild Every Frame

Creates a mobject that is destroyed and recreated every frame based on a lambda.

```python
# Syntax
mob = always_redraw(lambda: SomeMobject(...))
```

The lambda must return a complete Mobject. It runs every frame, so keep it lightweight.

### Dynamic Dashed Line Example

```python
t = ValueTracker(2)  # tracks current Q value

# Vertical dashed line that follows the tracker
v_line = always_redraw(lambda: DashedLine(
    axes.c2p(t.get_value(), 0),
    axes.c2p(t.get_value(), demand_func(t.get_value())),
    color="#10b981",
    stroke_width=2,
))

self.add(v_line)
self.play(t.animate.set_value(7), run_time=3)
```

### Dynamic Label Example

```python
t = ValueTracker(4)

price_label = always_redraw(lambda: MathTex(
    f"P = {demand_func(t.get_value()):.1f}",
    color="#1a1a1a",
    font_size=22,
).next_to(axes.c2p(0, demand_func(t.get_value())), LEFT))

self.add(price_label)
self.play(t.animate.set_value(8), run_time=3)
```

## DecimalNumber Tracking a ValueTracker

```python
t = ValueTracker(3.0)

decimal = DecimalNumber(
    t.get_value(),
    num_decimal_places=2,
    color="#1a1a1a",
    font_size=24,
)
decimal.add_updater(lambda d: d.set_value(t.get_value()))
decimal.add_updater(lambda d: d.next_to(some_mob, RIGHT))

self.add(decimal)
self.play(t.animate.set_value(8.5), run_time=3)
```

## mob.add_updater() — Custom Per-Frame Logic

```python
# Signature
mob.add_updater(func)           # func(mob) called every frame
mob.add_updater(func, call_updater=True)  # also run once immediately

# Example: label always above a dot
label.add_updater(lambda l: l.next_to(dot, UP, buff=0.2))

# Example: line always connects two dots
line.add_updater(lambda l: l.put_start_and_end_on(
    dot1.get_center(), dot2.get_center()
))
```

### Removing Updaters

```python
mob.clear_updaters()            # remove all updaters
mob.remove_updater(specific_func)  # remove one specific updater
```

## Pattern: Shifting Supply/Demand Curves

```python
shift = ValueTracker(0)

demand = always_redraw(lambda: axes.plot(
    lambda q: 8 - 0.8 * q + shift.get_value(),
    x_range=[0, 10],
    color="#3b82f6",
    stroke_width=3,
))

# Equilibrium dot that tracks the intersection
eq_dot = always_redraw(lambda: Dot(
    axes.c2p(
        solve_eq(shift.get_value()),  # your equilibrium solver
        eq_price(shift.get_value()),
    ),
    color="#10b981",
    radius=0.08,
))

self.add(demand, eq_dot)
self.play(shift.animate.set_value(2), run_time=2, rate_func=smooth)
```

## Pattern: Sliding Along a Curve

```python
t = ValueTracker(1)  # x-position on curve

dot = always_redraw(lambda: Dot(
    axes.c2p(t.get_value(), func(t.get_value())),
    color="#10b981",
    radius=0.08,
))

# Tangent line at current point
tangent = always_redraw(lambda: axes.plot(
    lambda x: func(t.get_value()) + deriv(t.get_value()) * (x - t.get_value()),
    x_range=[t.get_value() - 1, t.get_value() + 1],
    color="#f97316",
    stroke_width=2,
))

self.add(dot, tangent)
self.play(t.animate.set_value(8), run_time=4, rate_func=linear)
```

## Pattern: Parameter Sweep with Live Surplus

```python
tax = ValueTracker(0)

def q_eq_with_tax(t):
    # With per-unit tax t on suppliers: Qs = c + d*(P - t)
    return (a - c + d * t) / (b + d)

# Consumer surplus area redrawn each frame
cs = always_redraw(lambda: axes.get_area(
    demand,
    x_range=[0, q_eq_with_tax(tax.get_value())],
    bounded_graph=axes.plot(
        lambda q: eq_price_with_tax(tax.get_value()),
        x_range=[0, 10],
        color="#10b981",
    ),
    color="#93c5fd",
    opacity=0.3,
))

self.add(cs)
self.play(tax.animate.set_value(3), run_time=4)
```

## Pattern: Solow Model Steady-State Convergence

```python
k = ValueTracker(1)  # initial capital

investment = axes.plot(lambda x: s * A * x**alpha, x_range=[0.1, 50], color="#3b82f6")
depreciation = axes.plot(lambda x: delta * x, x_range=[0, 50], color="#ef4444")

k_dot = always_redraw(lambda: Dot(
    axes.c2p(k.get_value(), s * A * k.get_value()**alpha),
    color="#10b981",
))

# Arrow showing direction of capital accumulation
direction_arrow = always_redraw(lambda: Arrow(
    axes.c2p(k.get_value(), 0),
    axes.c2p(k.get_value() + 0.5 * np.sign(
        s * A * k.get_value()**alpha - delta * k.get_value()
    ), 0),
    color="#f97316",
    buff=0,
    stroke_width=3,
).shift(DOWN * 0.3))

self.add(k_dot, direction_arrow)
self.play(k.animate.set_value(k_star), run_time=5, rate_func=rush_from)
```

## Performance Tips

- `always_redraw` recreates the mobject every frame. For complex shapes, this can be slow.
- For simple property changes (position, color), prefer `add_updater`.
- Use `always_redraw` when the shape itself changes (curves with different parameters).
- For very smooth curves, consider reducing `x_range` precision during animation.
- Call `mob.suspend_updating()` and `mob.resume_updating()` to temporarily pause updaters.

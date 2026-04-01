# Rate Functions — Animation Easing

Rate functions map `t` in [0, 1] to an output in [0, 1], controlling animation speed curves.

## Built-in Rate Functions

### Primary Functions

| Function | Behavior | Economics Use Case |
|----------|----------|-------------------|
| `smooth` | Cubic bezier, ease in/out | **Default.** General curve shifts, label appearances |
| `linear` | Constant speed | Parameter sweeps, sliding along curves, time series |
| `rush_into` | Slow start, fast finish | "Collapse" effects, market crash, DWL appearing |
| `rush_from` | Fast start, slow finish | "Settling" into equilibrium, convergence to steady state |
| `there_and_back` | Goes to 1 then back to 0 | Pulse emphasis, temporary shift illustration |
| `there_and_back_with_pause` | Same but holds at peak | Show effect then revert |
| `double_smooth` | Extra smooth start and end | Very gentle transitions |
| `not_quite_there` | Approaches 1 but stops ~0.95 | "Approaching" but not reaching equilibrium |
| `lingering` | Reaches target early, holds | Quick action then display time |
| `exponential_decay` | Fast then asymptotic | Convergence to steady state |

### Additional Easing Functions

| Function | Behavior |
|----------|----------|
| `ease_in_sine` | Gentle acceleration |
| `ease_out_sine` | Gentle deceleration |
| `ease_in_out_sine` | Gentle S-curve |
| `ease_in_quad` | Quadratic acceleration |
| `ease_out_quad` | Quadratic deceleration |
| `ease_in_out_quad` | Quadratic S-curve |
| `ease_in_cubic` | Cubic acceleration |
| `ease_out_cubic` | Cubic deceleration |
| `ease_in_out_cubic` | Cubic S-curve |
| `ease_in_expo` | Exponential acceleration |
| `ease_out_expo` | Exponential deceleration |
| `ease_in_out_expo` | Exponential S-curve |
| `ease_in_bounce` | Bounces at start |
| `ease_out_bounce` | Bounces at end |
| `ease_in_elastic` | Elastic wobble at start |
| `ease_out_elastic` | Elastic wobble at end |

## Usage

```python
self.play(
    Transform(demand, demand_new),
    run_time=2,
    rate_func=smooth,       # any rate function here
)

# Different rate functions for different simultaneous animations
self.play(
    curve.animate.shift(RIGHT * 2),
    label.animate.shift(RIGHT * 2),
    run_time=2,
    rate_func=rush_from,
)
```

## Economics Animation Recommendations

### Curve Shifts (supply/demand shifts)

```python
# Standard shift: smooth (default) works well
self.play(Transform(demand, demand_new), run_time=1.5, rate_func=smooth)

# Sudden shock (e.g., oil price spike): rush_into
self.play(Transform(supply, supply_new), run_time=1, rate_func=rush_into)

# Gradual adjustment: ease_in_out_sine
self.play(Transform(supply, supply_new), run_time=2.5, rate_func=ease_in_out_sine)
```

### Equilibrium Convergence

```python
# Solow model converging to steady state: rush_from
self.play(k_tracker.animate.set_value(k_star), run_time=4, rate_func=rush_from)

# Cobweb convergence: linear (each step same speed)
for new_pos in cobweb_points:
    self.play(dot.animate.move_to(new_pos), run_time=0.5, rate_func=linear)

# Approaching but not quite reaching (e.g., asymptotic): not_quite_there
self.play(
    tracker.animate.set_value(target),
    run_time=3,
    rate_func=not_quite_there,
)
```

### Surplus Area Animations

```python
# Surplus appearing: smooth fade
self.play(FadeIn(cs_area), FadeIn(ps_area), run_time=1, rate_func=smooth)

# DWL appearing dramatically: rush_into
self.play(FadeIn(dwl_area), run_time=1.5, rate_func=rush_into)
```

### Parameter Sweeps

```python
# Tax increasing from 0 to t: linear for uniform pace
self.play(tax.animate.set_value(5), run_time=4, rate_func=linear)

# Price adjustment: exponential_decay for fast-then-slow
self.play(price.animate.set_value(p_eq), run_time=3, rate_func=exponential_decay)
```

### Emphasis / Indication

```python
# Pulsing an element: there_and_back
self.play(
    eq_dot.animate.scale(2),
    run_time=1,
    rate_func=there_and_back,
)

# Brief highlight: there_and_back_with_pause
self.play(
    area.animate.set_opacity(0.8),
    run_time=2,
    rate_func=there_and_back_with_pause,
)
```

## Custom Rate Functions

Any callable `f(t) -> float` where `f(0) = 0` and `f(1) = 1`.

```python
# Step function (instant jump at midpoint)
def step(t):
    return 0 if t < 0.5 else 1

# Oscillating approach (damped oscillation)
import math
def damped_oscillation(t):
    return 1 - math.exp(-5 * t) * math.cos(10 * t)

# Slow start, then sudden jump, then slow finish
def shock_rate(t):
    if t < 0.4:
        return 0.1 * t / 0.4
    elif t < 0.6:
        return 0.1 + 0.8 * (t - 0.4) / 0.2
    else:
        return 0.9 + 0.1 * (t - 0.6) / 0.4

self.play(
    Transform(supply, supply_shocked),
    run_time=3,
    rate_func=shock_rate,
)
```

## run_time Combinations

| Animation Type | rate_func | run_time | Effect |
|---------------|-----------|----------|--------|
| Draw axes | `smooth` | 1.0 | Quick setup |
| Draw curves | `smooth` | 1.5 | Standard reveal |
| Shift curve | `smooth` | 2.0 | Clear movement |
| Fast shift (shock) | `rush_into` | 1.0 | Sudden change |
| Convergence | `rush_from` | 3-5 | Slows into target |
| Parameter sweep | `linear` | 3-5 | Uniform pace |
| Write equation | `smooth` | 1.5 | Natural writing |
| Fade in area | `smooth` | 1.0 | Gentle appearance |
| Indicate | `there_and_back` | 1.0 | Quick pulse |
| Emphasis hold | `there_and_back_with_pause` | 2.0 | Pulse with hold |

## Visual Reference

```
smooth:              ___---===---___
linear:              ___---___---___
rush_into:           ___________---===
rush_from:           ===---___________
there_and_back:      ___---===---___
double_smooth:       ____----====----____
not_quite_there:     ___---===---__
exponential_decay:   ===---___________
```

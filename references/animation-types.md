# Animation Types — Complete Reference

## Creation Animations

| Animation | Usage | Notes |
|-----------|-------|-------|
| `Create(mob)` | Draw VMobject stroke | Best for curves, axes |
| `DrawBorderThenFill(mob)` | Draw outline then fill | Good for filled shapes |
| `Write(mob)` | Handwriting effect | Best for Text/MathTex |
| `FadeIn(mob)` | Opacity 0 to 1 | General purpose |
| `FadeIn(mob, shift=UP)` | Fade in with movement | Directional entrance |
| `GrowFromCenter(mob)` | Scale from 0 at center | Dots, circles |
| `GrowFromPoint(mob, point)` | Scale from specific point | Emphasis on origin |
| `GrowFromEdge(mob, edge)` | Grow from an edge | Bars in bar charts |
| `GrowArrow(arrow)` | Specific to Arrow | Shift indicator arrows |
| `ShowIncreasingSubsets(group)` | Show elements one by one | Data series reveal |
| `ShowSubmobjectsOneByOne(group)` | Similar, removes previous | Stepped reveal |
| `AddTextWordByWord(text)` | Word-by-word text | Explanations |

### Economics usage

```python
# Draw axes first, then curves
self.play(Create(axes), run_time=1)
self.play(Create(demand), Create(supply), run_time=1.5)

# Write labels and equations
self.play(Write(equation), run_time=1)

# Fade in shaded areas
self.play(FadeIn(cs_area), FadeIn(ps_area))

# Grow equilibrium dot
self.play(GrowFromCenter(eq_dot))
```

## Transform Animations

| Animation | Usage | Notes |
|-----------|-------|-------|
| `Transform(mob, target)` | Morph mob into target | mob reference stays same |
| `ReplacementTransform(mob, target)` | Morph and replace | target becomes the reference |
| `TransformFromCopy(mob, target)` | Copy mob, morph copy to target | Original stays |
| `TransformMatchingShapes(mob, target)` | Match by shape similarity | VGroups |
| `TransformMatchingTex(old, new)` | Match LaTeX substrings | Equation morphing |
| `MoveToTarget(mob)` | Animate to mob.target | After mob.generate_target() |
| `Restore(mob)` | Return to saved state | After mob.save_state() |
| `ApplyMethod(mob.method, *args)` | Animate any method | Legacy, prefer .animate |
| `ApplyFunction(func, mob)` | Apply function to mob | Custom transforms |
| `CounterclockwiseTransform(a, b)` | Rotate CCW during morph | |
| `ClockwiseTransform(a, b)` | Rotate CW during morph | |

### Transform vs ReplacementTransform

```python
# Transform: after animation, `a` now looks like b_target, but variable `a` still references it
self.play(Transform(a, b_target))
# `a` is still in the scene, just looks like b_target

# ReplacementTransform: `a` is removed, `b_target` is now in scene
self.play(ReplacementTransform(a, b_target))
# `b_target` is now the live object

# Economics: shifting a curve
demand_new = axes.plot(lambda q: 10 - 0.8*q, x_range=[0, 10], color="#3b82f6")
self.play(Transform(demand, demand_new))  # demand variable still valid
```

### MoveToTarget pattern

```python
mob.generate_target()
mob.target.shift(RIGHT * 2)
mob.target.set_color(RED)
self.play(MoveToTarget(mob))
```

### Save/Restore pattern

```python
curve.save_state()
self.play(curve.animate.shift(RIGHT * 2))  # shift curve
self.wait()
self.play(Restore(curve))  # snap back to original
```

## Fading Animations

| Animation | Usage | Notes |
|-----------|-------|-------|
| `FadeIn(mob)` | Fade in | |
| `FadeIn(mob, shift=DOWN*0.5)` | Fade in from direction | |
| `FadeIn(mob, scale=0.5)` | Fade in with scale | |
| `FadeOut(mob)` | Fade out | |
| `FadeOut(mob, shift=UP*0.5)` | Fade out with direction | |
| `FadeTransform(a, b)` | Cross-fade a into b | Smoother than Transform for different shapes |

```python
# Remove old surplus, fade in new surplus
self.play(FadeOut(old_cs), FadeOut(old_ps))
self.play(FadeIn(new_cs), FadeIn(new_ps))

# Or cross-fade
self.play(FadeTransform(old_cs, new_cs), FadeTransform(old_ps, new_ps))
```

## Indication Animations

| Animation | Usage | Notes |
|-----------|-------|-------|
| `Indicate(mob)` | Brief color flash + scale | Highlight element |
| `Circumscribe(mob)` | Draw circle/rect around | Draw attention |
| `Flash(point)` | Radial flash at point | Equilibrium found |
| `Wiggle(mob)` | Shake side to side | Something wrong/unstable |
| `FocusOn(point)` | Shrinking circle on point | Zoom attention |
| `ApplyWave(mob)` | Wave distortion | |
| `ShowPassingFlash(mob)` | Flash traveling along path | |

```python
# Highlight the equilibrium
self.play(Flash(axes.c2p(q_eq, p_eq), color="#10b981"))
self.play(Indicate(eq_label))

# Circle the deadweight loss
self.play(Circumscribe(dwl_area, color="#6b7280"))
```

## Movement Animations

```python
# Move along a path (e.g., along a curve)
self.play(MoveAlongPath(dot, demand_curve), run_time=3, rate_func=linear)
```

## Composition Animations

### AnimationGroup — simultaneous with individual timing

```python
self.play(AnimationGroup(
    Create(demand, run_time=1.5),
    Create(supply, run_time=1.5),
    Write(title, run_time=1),
    lag_ratio=0,  # 0 = all start together, 1 = sequential
))
```

### Succession — sequential in one play() call

```python
self.play(Succession(
    Create(demand),
    Create(supply),
    GrowFromCenter(eq_dot),
    lag_ratio=1,  # wait for each to finish
))
```

### LaggedStart — staggered start times

```python
# Stagger multiple elements appearing
labels = VGroup(label1, label2, label3, label4)
self.play(LaggedStart(
    *[FadeIn(l, shift=UP*0.3) for l in labels],
    lag_ratio=0.3,  # 30% overlap
    run_time=2,
))
```

### LaggedStartMap — LaggedStart with a function

```python
# Equivalent to LaggedStart but cleaner
self.play(LaggedStartMap(FadeIn, labels, lag_ratio=0.3))
self.play(LaggedStartMap(Create, curves, lag_ratio=0.5))
```

## Decision Tree for Economics Animations

```
Need to show a new object?
  Curve/axis/line  --> Create()
  Text/equation    --> Write()
  Shaded area      --> FadeIn()  or  DrawBorderThenFill()
  Dot/point        --> GrowFromCenter()

Need to change an existing object?
  Curve shifts     --> Transform(old, new)  or  .animate.shift()
  Equation morphs  --> TransformMatchingTex(old, new)
  Color change     --> .animate.set_color()
  Surplus resize   --> FadeTransform(old_area, new_area)

Need to remove?
  General          --> FadeOut()
  With direction   --> FadeOut(mob, shift=DOWN)

Need to highlight?
  Brief attention  --> Indicate()
  Equilibrium      --> Flash()  then  Indicate(label)
  Region           --> Circumscribe()

Multiple things at once?
  All together     --> self.play(anim1, anim2, anim3)
  Staggered        --> LaggedStart(...)
  Sequential       --> Succession(...)
```

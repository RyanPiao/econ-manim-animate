# Camera and Layout — Camera Control, VGroup Arrangement, Positioning

## Camera Reference

In a standard `Scene`, the camera is accessed via `self.camera`.

### Background Color

```python
self.camera.background_color = WHITE  # for lecture slides
self.camera.background_color = "#1a1a1a"  # dark mode
self.camera.background_color = BLACK  # default manim
```

### Camera Frame (MovingCameraScene)

For zoom and pan, use `MovingCameraScene` instead of `Scene`:

```python
class ZoomExample(MovingCameraScene):
    def construct(self):
        self.camera.background_color = WHITE
        # self.camera.frame is a Mobject you can animate

        # Zoom in (smaller width = more zoomed)
        self.play(self.camera.frame.animate.set(width=6))

        # Zoom out
        self.play(self.camera.frame.animate.set(width=14))

        # Pan to a point
        self.play(self.camera.frame.animate.move_to(axes.c2p(5, 5)))

        # Combined zoom + pan
        self.play(
            self.camera.frame.animate
                .move_to(axes.c2p(q_eq, p_eq))
                .set(width=4),
            run_time=2,
        )

        # Reset to default
        self.play(self.camera.frame.animate.move_to(ORIGIN).set(width=14))
```

### Default Frame Dimensions

- Default width: ~14.2 (config.frame_width)
- Default height: ~8 (config.frame_height)
- Origin (0, 0) is center of screen

## Economics Camera Patterns

### Zoom into Equilibrium

```python
# Show full diagram, then zoom to equilibrium area
self.play(Create(axes), Create(demand), Create(supply))
self.wait()

# Zoom in
self.play(
    self.camera.frame.animate.move_to(axes.c2p(q_eq, p_eq)).set(width=5),
    run_time=2,
    rate_func=smooth,
)
self.wait()

# Zoom back out
self.play(
    self.camera.frame.animate.move_to(ORIGIN).set(width=14),
    run_time=1.5,
)
```

### Pan Between Two Diagrams

```python
# Two side-by-side diagrams, pan between them
axes_left = Axes(...).shift(LEFT * 4)
axes_right = Axes(...).shift(RIGHT * 4)

# Start looking at left
self.camera.frame.move_to(LEFT * 4).set(width=8)

# Pan to right diagram
self.play(
    self.camera.frame.animate.move_to(RIGHT * 4),
    run_time=2,
)
```

## VGroup Arrangement

### .arrange() — Linear Layout

```python
group = VGroup(mob1, mob2, mob3)

group.arrange(DOWN, buff=0.5)       # vertical stack, 0.5 gap
group.arrange(RIGHT, buff=0.3)      # horizontal row
group.arrange(DOWN, aligned_edge=LEFT)  # left-aligned vertical stack
```

### .arrange_in_grid() — Grid Layout

```python
# 2x2 grid
group = VGroup(panel1, panel2, panel3, panel4)
group.arrange_in_grid(rows=2, cols=2, buff=0.5)

# Game theory payoff matrix
cells = VGroup(*[Text(str(i)) for i in range(9)])
cells.arrange_in_grid(rows=3, cols=3, buff=0.3)
```

## Positioning Methods

### Absolute Positioning

```python
mob.move_to(ORIGIN)              # center of screen
mob.move_to(axes.c2p(5, 3))     # at graph coordinates
mob.move_to(other_mob)           # same center as other
mob.move_to(other_mob.get_top()) # at top of other
```

### Relative Positioning

```python
mob.next_to(other, UP, buff=0.3)      # above with 0.3 gap
mob.next_to(other, RIGHT, buff=0.5)   # right with 0.5 gap
mob.next_to(other, DOWN + LEFT, buff=0.2)  # diagonal

# Align edges
mob.align_to(other, UP)    # align top edges
mob.align_to(other, LEFT)  # align left edges
```

### Edge and Corner Positioning

```python
mob.to_edge(UP, buff=0.5)     # top of screen
mob.to_edge(DOWN, buff=0.5)   # bottom
mob.to_edge(LEFT, buff=0.5)   # left
mob.to_edge(RIGHT, buff=0.5)  # right

mob.to_corner(UL, buff=0.5)   # upper-left corner
mob.to_corner(UR)              # upper-right
mob.to_corner(DL)              # lower-left
mob.to_corner(DR)              # lower-right
```

### Centering

```python
mob.center()           # move to ORIGIN
mob.shift(direction)   # relative shift
```

## Layout Patterns for Economics

### Title Bar Pattern

```python
title = Text("Supply and Demand", font_size=32, color="#1a1a1a")
title.to_edge(UP, buff=0.3)

# Subtitle
subtitle = Text("Effect of a Per-Unit Tax", font_size=22, color="#6b7280")
subtitle.next_to(title, DOWN, buff=0.15)
```

### Side-by-Side Before/After

```python
# Before diagram (left)
axes_before = Axes(
    x_range=[0, 10], y_range=[0, 10],
    x_length=5, y_length=4,
    axis_config={"color": "#1a1a1a", "stroke_width": 1.5},
).shift(LEFT * 3.5)

# After diagram (right)
axes_after = Axes(
    x_range=[0, 10], y_range=[0, 10],
    x_length=5, y_length=4,
    axis_config={"color": "#1a1a1a", "stroke_width": 1.5},
).shift(RIGHT * 3.5)

# Labels
before_label = Text("Before Tax", font_size=22, color="#1a1a1a")
before_label.next_to(axes_before, UP, buff=0.3)

after_label = Text("After Tax", font_size=22, color="#1a1a1a")
after_label.next_to(axes_after, UP, buff=0.3)
```

### Equation + Diagram Layout

```python
# Axes on left, equations on right
axes = Axes(..., x_length=5, y_length=4).shift(LEFT * 2.5)

equations = VGroup(
    MathTex(r"Q_d = 10 - 2P", color="#3b82f6"),
    MathTex(r"Q_s = -2 + 3P", color="#ef4444"),
    MathTex(r"Q_d = Q_s", color="#10b981"),
    MathTex(r"P^* = 2.4", color="#1a1a1a"),
    MathTex(r"Q^* = 5.2", color="#1a1a1a"),
).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
equations.shift(RIGHT * 3.5)
equations.set(font_size=24)
```

### Legend / Key Placement

```python
# Legend box in upper-right
legend_items = VGroup(
    VGroup(Line(LEFT*0.3, RIGHT*0.3, color="#3b82f6", stroke_width=3),
           Text("Demand", font_size=16, color="#1a1a1a")).arrange(RIGHT, buff=0.15),
    VGroup(Line(LEFT*0.3, RIGHT*0.3, color="#ef4444", stroke_width=3),
           Text("Supply", font_size=16, color="#1a1a1a")).arrange(RIGHT, buff=0.15),
    VGroup(Dot(radius=0.05, color="#10b981"),
           Text("Equilibrium", font_size=16, color="#1a1a1a")).arrange(RIGHT, buff=0.15),
).arrange(DOWN, buff=0.15, aligned_edge=LEFT)

legend_box = SurroundingRectangle(
    legend_items, color="#d1d5db", buff=0.15,
    fill_color=WHITE, fill_opacity=0.9, stroke_width=1,
)
legend = VGroup(legend_box, legend_items)
legend.to_corner(UR, buff=0.5)
legend.set_z_index(5)  # above everything
```

### Multi-Panel Economics Layout

```python
# 2x1: goods market on top, money market on bottom
goods_axes = Axes(x_length=5, y_length=3, ...).shift(UP * 1.8)
money_axes = Axes(x_length=5, y_length=3, ...).shift(DOWN * 1.8)

goods_title = Text("Goods Market (IS)", font_size=20, color="#1a1a1a")
goods_title.next_to(goods_axes, UP, buff=0.2)

money_title = Text("Money Market (LM)", font_size=20, color="#1a1a1a")
money_title.next_to(money_axes, UP, buff=0.2)
```

## ThreeDScene Camera

```python
class ThreeDEcon(ThreeDScene):
    def construct(self):
        # Set initial camera orientation
        self.set_camera_orientation(
            phi=60 * DEGREES,    # tilt from vertical (0=top-down, 90=side)
            theta=-45 * DEGREES, # rotation around z-axis
            zoom=0.8,            # zoom level
        )

        # Animate camera rotation
        self.begin_ambient_camera_rotation(rate=0.1)  # slow spin
        self.wait(5)
        self.stop_ambient_camera_rotation()

        # Animate to specific orientation
        self.move_camera(
            phi=75 * DEGREES,
            theta=-30 * DEGREES,
            run_time=2,
        )
```

## SurroundingRectangle

Useful for boxing equations or highlighting regions:

```python
box = SurroundingRectangle(
    equation,
    color="#10b981",
    buff=0.15,
    corner_radius=0.1,
    stroke_width=2,
)
self.play(Create(box))
```

## Brace

For labeling dimensions or ranges:

```python
brace = Brace(
    VGroup(point_a_mob, point_b_mob),
    direction=DOWN,
    color="#1a1a1a",
)
brace_label = brace.get_text("Tax Revenue", font_size=18)
brace_label.set_color("#8b5cf6")

self.play(GrowFromCenter(brace), Write(brace_label))
```

## Screen Coordinates Quick Reference

```
(-7, 4)  ----  (0, 4)  ----  (7, 4)     <- top edge
  |                |               |
  |                |               |
(-7, 0)  ---- (0, 0) ORIGIN  (7, 0)     <- center
  |                |               |
  |                |               |
(-7,-4)  ----  (0,-4)  ----  (7,-4)     <- bottom edge
```

Default frame: ~14.2 wide x ~8 tall. Axes typically centered or slightly left to leave room for labels/equations on the right.

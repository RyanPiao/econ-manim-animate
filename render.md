# /manim-render [scene] -- Render Scenes to Video/GIF

## Trigger Phrases
- "render the scene", "export animation", "create video"
- "make a GIF", "render in 1080p", "batch render"

## Workflow

1. Identify scene file and class name
2. Choose quality preset
3. Run `manim render` command
4. Report output path

---

## Quality Presets

| Flag | Resolution | FPS | Use Case |
|------|-----------|-----|----------|
| `-ql` | 480p (854x480) | 15 | Quick preview while iterating |
| `-qm` | 720p (1280x720) | 30 | Draft review |
| `-qh` | 1080p (1920x1080) | 60 | Lecture slides, final delivery |
| `-qk` | 4K (3840x2160) | 60 | High-res export, print |

## Basic Render Commands

```bash
# Preview quality (fastest)
manim render -ql scene_supply_demand.py SupplyDemand

# Lecture quality (recommended for final output)
manim render -qh scene_supply_demand.py SupplyDemand

# With preview window (opens after render)
manim render -qm -p scene_supply_demand.py SupplyDemand
```

Output lands in: `./animations/[project]/media/videos/scene_supply_demand/[quality]/SupplyDemand.mp4`

---

## GIF Export

For embedding in slides (reveal.js, PowerPoint, Google Slides):

```bash
# Render as GIF directly
manim render -ql --format=gif scene_supply_demand.py SupplyDemand

# Higher quality GIF
manim render -qm --format=gif scene_supply_demand.py SupplyDemand
```

Output: `./animations/[project]/media/videos/scene_supply_demand/[quality]/SupplyDemand.gif`

### Convert MP4 to GIF (more control)

```bash
# Using ffmpeg for better quality control
ffmpeg -i SupplyDemand.mp4 -vf "fps=15,scale=720:-1:flags=lanczos" -c:v gif SupplyDemand.gif

# Smaller file size with palette optimization
ffmpeg -i SupplyDemand.mp4 \
  -vf "fps=12,scale=640:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" \
  SupplyDemand.gif
```

---

## Transparent Background

For overlaying animations on custom slide backgrounds:

```bash
# Render with transparent background (produces .mov with alpha)
manim render -qh --transparent scene_supply_demand.py SupplyDemand
```

This generates a `.mov` file with alpha channel. To use in slides, convert to WebM:

```bash
ffmpeg -i SupplyDemand.mov -c:v libvpx-vp9 -pix_fmt yuva420p SupplyDemand.webm
```

Note: Set `config.background_color = None` or use `--transparent` flag. This overrides the white background default.

---

## Batch Rendering

Render all scenes in a file:

```bash
# All scenes in one file
manim render -ql scene_supply_demand.py -a

# Multiple specific files
for f in scene_supply_demand.py scene_islm.py scene_tax.py; do
    manim render -qh "$f"
done
```

### Batch script for a project

```bash
#!/bin/bash
# render_all.sh — render all scenes in a project
QUALITY="-qh"
SCENE_DIR="./animations/my_project/scenes"

for scene_file in "$SCENE_DIR"/scene_*.py; do
    echo "Rendering: $scene_file"
    manim render $QUALITY "$scene_file" -a
done
echo "All renders complete."
```

---

## Common Render Flags

| Flag | Description |
|------|-------------|
| `-p` | Preview: open video after render |
| `-a` | Render all scenes in the file |
| `--format=gif` | Output as GIF instead of MP4 |
| `--transparent` | Transparent background (alpha channel) |
| `-r 1920,1080` | Custom resolution |
| `--fps 30` | Custom frame rate |
| `-n 0,60` | Render only frames 0-60 (for debugging) |
| `-s` | Save last frame as PNG (for thumbnails) |
| `--disable_caching` | Force full re-render |
| `--media_dir ./media` | Custom output directory |

---

## File Naming Conventions

| Type | Path Pattern |
|------|-------------|
| Scene file | `./animations/[project]/scenes/scene_[topic].py` |
| MP4 output | `./animations/[project]/media/videos/scene_[topic]/[quality]/ClassName.mp4` |
| GIF output | `./animations/[project]/media/videos/scene_[topic]/[quality]/ClassName.gif` |
| PNG frame | `./animations/[project]/media/images/scene_[topic]/ClassName_ManimCE_v*.png` |
| Logs | `./animations/[project]/media/Tex/` (LaTeX cache) |

---

## Project manim.cfg

Place in the project root (`./animations/[project]/manim.cfg`):

```ini
[CLI]
media_dir = ./media
quality = medium_quality
preview = False

[renderer]
background_color = WHITE
```

Override per-render with command-line flags (they take precedence over the config file).

---

## Integration with reveal.js Slides

### Embed MP4

```html
<section>
  <h3>Supply and Demand</h3>
  <video data-autoplay loop muted width="720">
    <source src="media/SupplyDemand.mp4" type="video/mp4">
  </video>
</section>
```

### Embed GIF (simpler, larger file)

```html
<section>
  <h3>Supply and Demand</h3>
  <img src="media/SupplyDemand.gif" width="720" />
</section>
```

### Fragment-controlled playback

```html
<section>
  <video id="sd-video" width="720" muted>
    <source src="media/SupplyDemand.mp4" type="video/mp4">
  </video>
  <script>
    Reveal.on('fragmentshown', event => {
      if (event.fragment.dataset.video === 'sd') {
        document.getElementById('sd-video').play();
      }
    });
  </script>
</section>
```

### Copy media to slides directory

```bash
# After rendering, copy outputs to the slides asset folder
cp ./animations/my_project/media/videos/scene_supply_demand/1080p60/SupplyDemand.mp4 \
   ./slides/assets/media/
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| LaTeX errors | Check `media/Tex/` logs; install missing packages with `sudo tlmgr install <pkg>` |
| Slow render | Use `-ql` for iteration, `-qh` only for final |
| Large GIF file | Reduce fps (12-15), scale down, or use MP4 instead |
| Cached stale render | Pass `--disable_caching` or delete `media/` |
| White background not applying | Ensure `config.background_color = WHITE` in scene or `manim.cfg` |
| ffmpeg codec error | `brew upgrade ffmpeg` |

## Tips

- Always iterate with `-ql` (preview quality). Only render `-qh` for the final version.
- Use `-s` to grab a still frame for slide thumbnails without rendering the full animation.
- GIFs over 10MB are unwieldy -- prefer MP4 with `data-autoplay` in reveal.js.
- The `--transparent` flag is great for dark-themed slides where white backgrounds clash.

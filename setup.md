# /manim-setup — Install & Configure Manim

## Prerequisites (macOS)

```bash
# 1. System dependencies
brew install py3cairo ffmpeg pango pkg-config

# 2. LaTeX (for MathTex rendering)
brew install --cask basictex
# After install, add to PATH:
eval "$(/usr/libexec/path_helper)"
# Install required LaTeX packages:
sudo tlmgr update --self
sudo tlmgr install standalone preview doublestroke relsize fundus-calligra \
  wasysym physics dvisvgm.x86_64-darwin dvisvgm rsfs wasy jknapltx \
  cm-super babel-english gnu-freefont

# 3. Manim Community Edition
pip install manim
```

## Verify Installation

Create a test file `test_manim.py`:

```python
from manim import *

class TestScene(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2])
        curve = axes.plot(lambda x: 10 - x, color=BLUE)
        label = MathTex(r"Q_d = 10 - P").to_edge(UP)
        self.play(Create(axes), Write(label))
        self.play(Create(curve))
        self.wait(1)
```

Render:
```bash
manim render -ql test_manim.py TestScene
```

If it produces a video in `media/videos/`, the installation is working.

## Project Configuration

Create `manim.cfg` in project root:

```ini
[CLI]
media_dir = ./media
quality = medium_quality
preview = True

[renderer]
background_color = WHITE
```

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `cairo` not found | `brew reinstall py3cairo` then `pip install --force-reinstall manim` |
| LaTeX errors | Run `sudo tlmgr install <missing-package>` from error message |
| ffmpeg codec error | `brew upgrade ffmpeg` |
| `dvisvgm` not found | `sudo tlmgr install dvisvgm` and ensure `/Library/TeX/texbin` is in PATH |
| White background not working | Set `background_color = WHITE` in `manim.cfg` or pass `--background_color WHITE` |

## Virtual Environment (Recommended)

```bash
cd ./animations/my_project
python -m venv .venv
source .venv/bin/activate
pip install manim numpy scipy
```

# Flappy Bird

A Flappy Bird clone built with Python and Pygame. Flap to stay airborne, weave between scrolling pipes, and rack up a score before you clip one.

## Features

- Scrolling parallax background
- Gravity and flap-based bird physics
- Procedurally generated pipes with randomised gap positions, recycled as they scroll off-screen
- Rectangle-based collision detection for the bird and both pipes
- A dedicated start menu screen
- A Game Over screen with a restart option
- Live score counter
- Fullscreen toggle

## Controls

| Key | Action |
| --- | --- |
| Space / Up arrow | Flap |
| Enter | Start the game from the menu |
| R | Return to the menu after Game Over |
| F | Toggle fullscreen |
| Esc | Quit |

## How to play

- The bird falls under gravity. Press Space or Up to flap and climb.
- Fly through the gaps between the pipes without touching them.
- Each pipe you pass adds a point to your score.
- Touching a pipe, the ground, or flying above the top of the screen ends the run. Press R to return to the menu and try again.

## Requirements

- Python 3
- pygame-ce

```
pip install pygame-ce
```

## Running from source

1. Clone or download this repository.
2. Make sure the `assets` folder is next to the game's `.py` file and contains the images listed below.
3. Run:

```
python flappy.py
```

## Project structure

```
Flappy-Bird/
├── flappy.py
├── README.md
└── assets/
    ├── bird.png
    ├── pipe.png
    ├── pipe2.png
    ├── background.jpg
    └── backgroundmenu.jpg
```

## Building a Windows executable

The game loads its images through a helper that works both from source and from a PyInstaller build.

```
pip install pyinstaller
python -m PyInstaller --onefile --windowed --name FlappyBird --add-data "assets;assets" flappy.py
```

The executable appears in the `dist` folder. Leave out `--windowed` while testing, so error messages stay visible in the console.

## Known issues
- The Windows executable may be flagged by antivirus software as a false positive, which is common for PyInstaller one-file builds.

## Credits

- Based on the Flappy Bird tutorial on GeeksforGeeks

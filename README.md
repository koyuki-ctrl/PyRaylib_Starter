# Raylib Base Game Starter

A simple Python game starter built with Raylib. Created by **Aina**, this starter provides a clean, modular architecture for quickly building a Raylib game.

![Architecture Diagram](raylib_python_architecture.png)

## Architecture

The project uses a lightweight, layered architecture:

- `main.py`
  - Entry point for the application.
  - Creates a `Game` instance and starts the main loop.

- `src/core/game.py`
  - Contains the `Game` class.
  - Initializes the window and runs the game loop.
  - Calls rendering methods each frame.
  - Keeps game logic and drawing inside the main loop.

- `src/core/window.py`
  - Contains the `Window` class.
  - Manages Raylib window initialization.
  - Starts and ends frame rendering.
  - Checks whether the window should close.

- `src/core/settings.py`
  - Defines configuration constants: width, height, title, FPS.
  - Makes it easy to change window settings.

## How it works

1. `main.py` imports `Game` from `src/core/game.py`.
2. `Game.__init__()` creates a `Window` instance using values from `settings.py`.
3. `Game.run()` starts the main loop:
   - `window.should_close()` checks whether the user requested a close.
   - `window.begin_frame()` starts a new rendering frame.
   - Drawing and game logic happen between `begin_frame()` and `end_frame()`.
   - `window.end_frame()` ends the frame and displays it.
4. When the loop finishes, `window.close()` closes the window cleanly.

## Project structure

- `assets/`: game resource folders (`images/`, `sounds/`, `fonts/`, `maps/`, `sprites/`, `tiles/`).
- `src/`: main source code.
  - `core/`: game engine and window handling.
  - `entities/`: game object classes.
  - `scenes/`: screen and scene management.
  - `utils/`: utility helpers.
- `tests/`: automated tests.
- `raylib_python_architecture.png`: architecture diagram for this starter.

## Running

Install dependencies, then run the project:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

## Customization

- Add your game logic in `src/core/game.py`.
- Create new scene classes in `src/scenes/`.
- Add entities under `src/entities/`.
- Store resources in the `assets/` folder.

## Key points

- This starter is designed to be simple and easy to understand.
- The `Game` / `Window` separation isolates game logic from Raylib management.
- Configuration is centralized in `src/core/settings.py`.
- The attached architecture diagram is available in `raylib_python_architecture.png`.

## Author

This Raylib starter was created by **Aina**.

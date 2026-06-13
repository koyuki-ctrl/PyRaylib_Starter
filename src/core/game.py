"""Game module for the Raylib Base Game starter."""

import raylib as rl
from src.core.window import Window
from src.core.settings import WIDTH, HEIGHT, TITLE, FPS


class Game:
    """Main game application class.

    Manages the window and the main game loop for rendering and input.
    """

    def __init__(self) -> None:
        """Initialize the game and create the main window."""
        self.window = Window(WIDTH, HEIGHT, TITLE, FPS)

    def run(self) -> None:
        """Run the main game loop until the user closes the window."""
        try:
            while not self.window.should_close():
                self.window.begin_frame()
                # Game logic and drawing code goes here
                rl.DrawText(
                    b"Hello, Raylib!",
                    WIDTH // 2 - 50,
                    HEIGHT // 2 - 10,
                    20,
                    rl.GRAY
                )
                self.window.end_frame()
            self.window.close()
        except Exception as e:
            print(f"An error occurred: {e}")
            self.window.close()

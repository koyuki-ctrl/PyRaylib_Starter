"""Window wrapper for the Raylib Base Game starter."""

import raylib as rl


class Window:
    """Encapsulates Raylib window and frame management."""

    def __init__(
            self,
            width: int,
            height: int,
            title: str,
            fps: int = 60
    ) -> None:
        """Create and configure the Raylib window."""
        self.width = width
        self.height = height
        rl.InitWindow(width, height, title.encode("utf-8"))
        rl.SetTargetFPS(fps)

    def begin_frame(self, bg_color=rl.BLACK) -> None:
        """Begin a new frame and clear the background."""
        rl.BeginDrawing()
        rl.ClearBackground(bg_color)

    def end_frame(self) -> None:
        """End the current frame and submit it to the window."""
        rl.EndDrawing()

    def should_close(self) -> bool:
        """Return True when the window should close."""
        return rl.WindowShouldClose()

    def close(self) -> None:
        """Close the Raylib window and clean up resources."""
        rl.CloseWindow()

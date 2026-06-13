#!/usr/bin/env python3
"""Entry point for the Raylib Base Game starter."""

from src.core.game import Game


def main() -> None:
    """Create the game instance and run the main loop."""
    Game().run()


if __name__ == "__main__":
    main()

# BouncyBall: Flappy Ball Game with Kivy

A simple "flappy ball" style game built with [Kivy](https://kivy.org/), where you guide a bouncing ball between moving pillars. Press the space bar to jump and avoid hitting the pillars or the edges. Track your score and try to beat your high score!

## Features

- Ball physics and gravity
- Randomly generated pillar obstacles with gaps
- Score tracking for each successful pass
- Game over screen with score display
- Easy keyboard controls (space bar to jump)
- Multiple screens using Kivy's `ScreenManager`

## How to Play

- Press the **space bar** to start the game and to make the ball jump.
- Guide the ball through the gaps between the pillars.
- Don't let the ball hit the top/bottom of the screen or a pillar!
- Each time you pass a pillar pair, your score increases.
- When you lose, your score is displayed and you can restart.

## Installation

1. **Clone the repository:**
    ```bash
    git clone https://github.com/Bwhitmeyer/Pong-game-using-kivy.git
    cd Pong-game-using-kivy
    ```

2. **Install Kivy:**
    ```bash
    pip install kivy
    ```

3. **Run the game:**
    ```bash
    python main.py
    ```

## Requirements

- Python 3.7+
- Kivy 2.0.0 or newer

## File Structure

- `main.py` — Main application file containing all game logic and UI
- `README.md` — This documentation

## Customization

- Adjust gravity, pillar gap, and speed in `main.py` for different gameplay.
- Add graphics, sound, or more complex scoring for additional features.

## License

MIT License. See [LICENSE](LICENSE) for details.

## Credits

Built by [Bwhitmeyer](https://github.com/Bwhitmeyer) using [Kivy](https://kivy.org/).

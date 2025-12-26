# Catch the Ball Game 🏀

A fun and engaging `pygame` based game where you catch falling balls with a basket! Test your reflexes and aim for the high score!

## Features

- **Intuitive Controls**: Move the basket with arrow keys or A/D keys
- **Score System**: Earn 10 points for each ball caught
- **Lives System**: Start with 3 lives, lose one for each missed ball
- **Timer**: Track how long you survive
- **Leaderboard**: Top 10 high scores saved automatically
- **Difficulty Levels**: Choose between Easy, Medium, and Hard
- **Sound Effects**: Catch, miss, and game over sounds
- **Visual Assets**: Custom sprites for basket, balls, and background
- **Game States**: Menu, Playing, Game Over, Leaderboard, and Options
- **Play Again**: Quick restart after game over

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. Clone the repository:

```bash
git clone https://github.com/code-with-nehith/catch-the-ball.git
cd catch-the-ball
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Generate placeholder assets:

```bash
python generate_assets.py
```

4. Run the game:

```bash
python catch_the_ball.py
```

## How to Play

### Controls

- **LEFT/RIGHT Arrow Keys** or **A/D**: Move basket left/right
- **SPACE**: Start game / Play again
- **ESC**: Return to menu / Quit game
- **UP/DOWN**: Navigate menu
- **ENTER**: Select menu option

### Gameplay
1. Start the game from the main menu
2. Move your basket left and right to catch falling balls
3. Each caught ball gives you 10 points
4. Missing a ball costs you one life
5. Game ends when you run out of lives
6. Try to beat your high score!

### Menu Options
- **Play**: Start a new game
- **Leaderboard**: View top 10 high scores
- **Options**: Change difficulty and toggle sounds
- **Quit**: Exit the game

### Difficulty Levels
- **Easy**: Slower ball spawn rate, easier to catch
- **Medium**: Moderate challenge (default)
- **Hard**: Fast-paced action, requires quick reflexes

## Project Structure

```
catch-the-ball/
├── catch_the_ball.py      # Main game file
├── generate_assets.py     # Script to create placeholder assets
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore           # Git ignore file
└── assets/              # Game assets folder
    ├── images/          # Image assets
    │   ├── basket.png   # Basket sprite
    │   ├── ball.png     # Ball sprite
    │   ├── background.png # Background image
    │   └── button.png   # Button sprite
    └── sounds/          # Sound assets
        ├── catch.wav    # Catch sound effect
        ├── miss.wav     # Miss sound effect
        ├── gameover.wav # Game over sound
        └── click.wav    # UI click sound
```

## Leaderboard

High scores are automatically saved to `scores.json` in the game directory. The leaderboard tracks:
- Score (number of balls caught × 10)
- Survival time in seconds
- Date and time of achievement

## Development

### Code Structure

The game is built with object-oriented programming principles:

- **Game Class**: Main game controller, handles states and rendering
- **Basket Class**: Player-controlled basket with collision detection
- **Ball Class**: Falling ball objects with physics

### Game States

1. **Menu**: Main menu with options
2. **Playing**: Active gameplay
3. **Game Over**: Shows final score and allows replay
4. **Leaderboard**: Displays high scores
5. **Options**: Game settings and preferences
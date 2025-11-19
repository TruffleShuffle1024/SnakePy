# SnakePy
A clean, fast, Python-powered remake of the classic Snake game.

## 📌 About the Game

SnakePy is a simple yet polished Python remake of the classic Snake arcade game, built using Pygame. The goal is straightforward—eat food, grow longer, and survive as long as possible without hitting the walls or your own tail.

This project was created as a learning exercise to practice Python fundamentals, game loops, collision detection, file handling, and event-driven programming.

## 🎮 Features

Smooth snake movement with simple directional controls

Food spawning system with random placement

Score tracking and persistent high score, automatically saved to a file

Game Over screen with restart or quit options

Speed scaling: snake gets faster every time you earn 50 points

Sidebar UI showing:

Current Score

High Score

Current Speed

Clean, readable Python code designed for beginners learning Pygame

## 🕹️ Controls

| Key | Action |
|-----|--------|
| Arrow Keys | Move Up / Down / Left / Right |
| SPACE | Restart after Game Over |
| Q | Quit Game |

## 📦 Installation

Make sure you have Python installed, then install Pygame:
```bash
   pip install pygame
```

Clone or download this project, then run:
```bash
   python snake.py
```
## 📁 File Structure
```
SnakePy/
├── snake.py
├── high_score.txt   # Automatically created if missing
└── README.md
```
## 🔥 How It Works (Behind the Scenes)

Uses a main game loop with controlled FPS to manage movement

Snake body stored as a list of coordinate segments

Collision detection for:

Wall boundaries

Self-intersection

High score stored in a simple text file for persistence

Dynamic speed increases based on score milestones

## 💡 Future Improvements

Add sound effects for eating and game over

Add a main menu

Difficulty settings

Skin/themes for snake and board

Add borders or wrap-around mode

Add snake animations

## 📜 License

This project is open source and available for personal and educational use.
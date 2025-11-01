# Tic Tac Toe AI (Python)

A simple Tic Tac Toe (X & O) game where you can play against a Python-powered computer opponent.
The computer uses a combination of rule-based heuristics and strategic move prediction to make intelligent decisions — including detecting winning moves, blocking the player, and anticipating diagonal traps.

---

## Features

* Play directly in the terminal
* Intelligent AI that:

  * Blocks opponent’s winning moves
  * Prioritizes center and corner plays
  * Detects diagonal traps
  * Seeks immediate winning opportunities
* Simple and lightweight (no external dependencies)
* Fully written in pure Python

---

## How It Works

The AI uses several helper functions to make its decisions:

| Function                | Description                                          |
| ----------------------- | ---------------------------------------------------- |
| `get_board_summary()`   | Extracts available, computer, and opponent positions |
| `get_next()`            | Chooses the next best move based on available spaces |
| `get_winning_next()`    | Checks for any potential winning move                |
| `check_diagonal_lock()` | Detects diagonal traps and blocks them               |

The logic is built around all possible winning combinations on a 3x3 grid:

```python
winning_options = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6],
]
```

---

## How to Run

### 1. Clone this repository

```bash
git clone https://github.com/<your-username>/tic-tac-toe-ai.git
cd tic-tac-toe-ai
```

### 2. Run the game

```bash
python main.py
```

---

## Gameplay

The board positions are represented by indices `0–8`:

```
 _________________
|  0  |  1  |  2  |
|_____|_____|_____|
|  3  |  4  |  5  |
|_____|_____|_____|
|  6  |  7  |  8  |
|_____|_____|_____|
```

When prompted, enter a number (0–8) to place your mark (O).
The computer automatically plays as X.

---

## Example

```
Computer plays X in 4

 _________________
|     |     |     |
|     |     |     |
|_____|_____|_____|
|     |  X  |     |
|_____|_____|_____|
|     |     |     |
|_____|_____|_____|

Select position to play: 0
Player plays O in 0
...
🤖 Computer wins! 🥳
```

---

## Requirements

* Python 3.8+
* No external libraries needed

---

## Author

## Author

**Samson Olaide**  
Backend Developer | Python Enthusiast  
[GitHub](https://github.com/SOO2023)

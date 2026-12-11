# Blackjack Game (Python CLI)

A command-line **Blackjack** game built in Python that implements classic house rules, modular game-logic functions, dynamic Ace scoring, and an automated dealer.

---

## Project Overview

This project simulates a full round-based game of Blackjack between a player and a computer dealer in the terminal. It was built to practice clean Python architecture, modular function design, state management, and edge-case handling in game logic.

### House Rules Implemented
- **Unlimited Deck:** Cards are drawn with replacement from `[11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]`, where face cards (Jack, Queen, King) count as `10`.
- **Natural Blackjack:** A two-card hand totaling `21` (Ace + 10) is detected immediately and ends the round.
- **Flexible Ace:** An Ace (`11`) automatically converts to `1` whenever the hand total exceeds `21`.
- **Dealer AI:** After the player stands, the computer dealer continues drawing cards until its score reaches at least `17`.

---

## Features

- **Modular Function Design:** Separated into focused functions (`deal_card`, `calculate_score`, `compare_cards_give_result`, `play_game`).
- **Natural Blackjack & Bust Detection:** Checks for Blackjack (`0` sentinel) or bust (`> 21`) before prompting for additional hits.
- **Dynamic Ace Adjustment:** Handles single or multiple Aces cleanly using a `while` loop when a hand exceeds `21`.
- **Input Validation & Replay Loop:** Normalizes user input (`.strip().lower()`), handles invalid entries gracefully, and lets the player start new rounds without restarting the script.
- **Custom ASCII Art:** Displays a stylized Blackjack banner from `art.py` at the start of each round.

---

## Screenshots

### Game Start & Initial Deal
![Gameplay Start](screenshots/gameplay-start.png)

### Final Hand & Outcome
![Gameplay Result](screenshots/gameplay-result.png)

---

## Tech Stack

- **Language:** Python 3
- **Standard Library:** `random` (`random.choice`)
- **Core Concepts Showcased:**
  - Functions & return values
  - Loops (`while`) & conditional branching (`if`/`elif`/`else`)
  - List manipulation & built-in `sum()` / `len()`
  - CLI I/O & input validation (`__name__ == "__main__"` entry point)

---

## Project Structure

```text
blackjack-game/
├── main.py                  # Core game loop and Blackjack logic
├── art.py                   # ASCII logo displayed at round start
├── screenshots/
│   ├── gameplay-start.png   # Initial deal & ASCII banner
│   └── gameplay-result.png  # Final hand comparison & result
├── .gitignore               # Excludes __pycache__ and local env files
└── README.md                # Project documentation
```

---

## How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/Preet-gosai/blackjack-python.git
   cd blackjack-python
   ```

2. **Run the game**
   ```bash
   python main.py
   ```

# Blackjack (Simplified)

A text-based terminal game built as part of the **Data Analyst Bootcamp** at **Ironhack**. This project demonstrates core Python concepts including data structures, functions, flow control, loops, modules, error handling, and documentation.

## 🎮 About the Game

**Blackjack (Simplified)** is a card game where the player competes against the dealer. The objective is to get as close to 21 points as possible without going over.

### Win Condition
- The player wins by having a hand value closer to 21 than the dealer without exceeding 21.
- A natural Blackjack (Ace + 10-value card on the first two cards) beats any non-Blackjack hand.

### Lose Condition
- The player loses by going over 21 (busting).
- The player also loses if the dealer's hand is closer to 21 without busting.

## 🛠️ Tech Stack

- **Python** (3.x)
- Terminal-based CLI

## 📂 Project Structure

├── main.ipynb # Main notebook with the game implementation
├── game.py # Core game logic (deck, cards, game flow)
├── data.py # Data structures and game data (card values, etc.)
├── utils.py # Utility functions (input validation, display helpers)
└── README.md # Project documentation

## 🚀 How to Run

### Option 1: Run from the notebook
1. Open `main.ipynb` in Jupyter Notebook or JupyterLab.
2. Run all cells in order.
3. Follow the terminal prompts to play.

### Option 2: Run from the terminal
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-folder>
python main.ipynb


## 📖 Key Concepts Demonstrated

Concept	Where It’s Used
Lists	Deck of cards, player/dealer hands
Dictionaries	Card values, game state tracking
Functions	Modular, reusable code (start_game, etc.)
Flow Control	if/elif/else for game logic
Loops	while and for loops for game turns
Modules	random, os, and custom modules
Error Handling	try/except for input validation
Documentation	Comments and docstrings throughout

## 🧪 Game State
The game state is stored in a dictionary and updated throughout gameplay:

game_state = {
    "score": 0,
    "lives": 3,
    "game_over": False
}
## 🎯 Presentation Slides
This project was presented as part of the Ironhack Data Analyst Bootcamp first project week. The presentation covered:

Introduction — Project title, assigned game, and author
Game Overview — Objectives, win and lose conditions
Technical Design — Data structures, game state, and key functions
Biggest Challenge — Problem-solving approach
Demo — Live demonstration of the game

https://canva.link/7q9w0u8s1i3bir0

The game is fully playable from the terminal.
All user input is validated to prevent errors.
Code is modular and well-documented for readability.

📄 License
This project was created as part of the Ironhack Data Analyst Bootcamp for educational purposes.


# 🪨📄✂️ Rock, Paper, Scissors – Python CLI Game

A simple **command-line Rock, Paper, Scissors game** written in Python.  
Play against the computer, see ASCII art for each move, and replay as many times as you want.

This project is beginner-friendly and great for practicing:
- Python functions
- Loops and conditionals
- User input validation
- Modules and imports

---

## 🎮 How the Game Works

1. You choose:
   - `0` → Rock  
   - `1` → Paper  
   - `2` → Scissors
2. The computer randomly selects its move.
3. Both choices are displayed using ASCII art.
4. The game determines the winner.
5. You can choose to play again or exit.

---

## 📁 Project Structure

```
.
├── rock_scissors_paper.py   # Main game logic
├── ascii_art.py             # ASCII art for rock, paper, and scissors
└── README.md                # Project documentation
```


---

## ▶️ How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/rock-paper-scissors-python.git
   ```
2. Navigate into the project folder:
   ```bash
   cd rock-paper-scissors-python
   ```
3. Run the game:
   ```bash
   python rock_scissors_paper.py
   ```

---

## 💡 Example Gameplay

```
What do you choose? Type 0 for rock, 1 for paper or 2 for scissors.
0

You choose "rock"
[ASCII ART]

Computer choose "scissors"
[ASCII ART]

You win!
```

---

## 🧠 Game Logic Overview

- Input validation ensures only valid numbers are accepted.
- The computer’s choice is generated using Python’s `random` module.
- Game rules are handled in a dedicated function for clarity.
- ASCII art is imported from a separate file to keep the code clean and modular.

---

## 🚀 Possible Improvements

- Add score tracking
- Add best-of-3 or best-of-5 mode
- Add a GUI or web version
- Make it cross-platform (`cls` vs `clear`)

---

## 📄 License

This project is open-source and free to use for learning and personal projects.

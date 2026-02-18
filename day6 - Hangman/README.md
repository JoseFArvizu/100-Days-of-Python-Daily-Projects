# 🕹️ Hangman Game (Python)

A simple command-line implementation of the classic Hangman game built
in Python. The player must guess the hidden word letter by letter before
running out of lives.

------------------------------------------------------------------------

## 📌 Features

-   Random word selection from a predefined word list
-   ASCII art visualization of hangman stages
-   6 lives per game
-   Input validation for repeated guesses
-   Win/lose condition detection
-   Clean and simple terminal-based interaction

------------------------------------------------------------------------

## 📂 Project Structure

. ├── hangman.py \# Main game logic\
├── words.py \# Contains the list of possible words\
├── hangman_art.py \# ASCII art for logo and hangman stages\
└── README.md

------------------------------------------------------------------------

## 🚀 How to Run

### 1️⃣ Clone the repository

git clone https://github.com/your-username/your-repo-name.git\
cd your-repo-name

### 2️⃣ Run the game

python hangman.py

Make sure you are using Python 3.x.

------------------------------------------------------------------------

## 🎮 How the Game Works

1.  The program randomly selects a word from word_list.
2.  The player has 6 lives.
3.  Each incorrect guess:
    -   Reduces one life
    -   Displays the next hangman ASCII stage
4.  The game ends when:
    -   The player guesses all letters correctly (Win)
    -   The player runs out of lives (Loss)

------------------------------------------------------------------------

## 🛠 Requirements

-   Python 3.x
-   No external libraries required (only built-in random module)

------------------------------------------------------------------------

## 📈 Possible Improvements

-   Add difficulty levels
-   Add input validation (prevent numbers/symbols)
-   Track previously guessed letters separately
-   Add scoring system
-   Convert to a GUI version (Tkinter or PyGame)
-   Add multiplayer mode
-   Add unit tests

------------------------------------------------------------------------

## 📚 Learning Purpose

This project demonstrates:

-   Loops and conditionals
-   List manipulation
-   String handling
-   Basic game logic
-   Modular project structure
-   Working with external Python files

------------------------------------------------------------------------

## 🧑‍💻 Author

Jose Francisco Arvizu Astorga

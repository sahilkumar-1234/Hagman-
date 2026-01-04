

# 🎯 Hangman Game (Python)

<p align="center">
  <img src="https://img.shields.io/badge/Python-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Game-CLI-success" />
  <img src="https://img.shields.io/badge/Beginner-Friendly-orange" />
</p>

<p align="center">
  <img src="https://img.shields.io/github/languages/top/hakla0123456789-lang/hangman?style=flat" />
  <img src="https://img.shields.io/badge/status-active-success" />
</p>

---

## 🧠 Introduction

This is a **command-line Hangman game** written in **Python**.
The game randomly selects a word, and the player must guess it **letter by letter** before running out of lives.

It includes:

* ASCII hangman graphics 🎨
* Score tracking 🏆
* Time tracking ⏱️
* Replay functionality 🔁

---

## 📋 Table of Contents

* Introduction
* Features
* Tech Stack
* How to Play
* Installation
* Usage
* Game Rules
* Project Structure
* Future Improvements
* License

---

## ✨ Features

* 🎯 Random word selection
* 🧠 Intelligent letter-position mapping
* ❤️ Limited lives (classic Hangman rules)
* 🎨 ASCII hangman drawings
* ⏱️ Time tracking per game
* 🏆 Score system (+10 for every win)
* 🔁 Play-again option
* ❌ Input validation (empty & repeated guesses)

---

## 🛠️ Tech Stack

| Technology    | Purpose                   |
| ------------- | ------------------------- |
| 🐍 **Python** | Core programming language |
| 🎲 **random** | Word selection            |
| ⏱️ **time**   | Time tracking             |

---

## 🎮 How to Play

1. A word is randomly selected from a predefined list
2. Guess **one letter at a time**
3. Correct guesses reveal letters
4. Wrong guesses reduce lives
5. Win by guessing all letters before lives reach zero

---

## 🔧 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/hangman-game.git
cd hangman-game
```

*(Or simply copy the Python file)*

---

## 🚀 Usage

Run the game using Python:

```bash
python hangman.py
```

Make sure Python **3.x** is installed.

---

## 📜 Game Rules

* Maximum lives: **6**
* One letter per guess
* Repeated guesses are not allowed
* Empty inputs are rejected
* Score increases by **10 points** for each win

---

## 📁 Project Structure

```
hangman-game/
├── hangman.py        # Main game script
└── README.md         # Documentation
```

---

## 🧪 Example Gameplay

```
🎯 NEW GAME STARTED
Word: -----

Guess a letter: s
❌ Wrong guess! Lives left: 5

Guess a letter: m
✅ Correct: m-m--
```

---

## 🔮 Future Improvements

* 🔊 Sound effects
* 📚 Larger word dictionary
* 🧩 Difficulty levels
* 🎨 Colored terminal output
* 📦 Save high scores
* 🧪 Unit tests

---

## 📄 License

This project is **open-source**.
You may add an **MIT License** for public use.

---

⭐ **If you enjoyed the game, give it a star!**
Made with ❤️ in Python



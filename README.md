# 🎯 Project-1: Random Number Guessing Game

A simple and fun number guessing game built with Python.

---

## 📝 Description

This is a number guessing game where the player has to guess a randomly selected number between **1 and 100** within a limited number of attempts based on the chosen difficulty level.

---

## ✨ Features

- Random number generation between 1 and 100
- Two difficulty levels:
  - **Easy** → 10 attempts
  - **Hard** → 5 attempts
- Instant feedback after every guess (`Too High` / `Too Low`)
- Success and failure messages

---

## 🧠 Algorithm

1. Generate a random number between 1 and 100.
2. Ask the player to choose a difficulty level (`EASY` or `HARD`).
   - **EASY** → Player gets 10 attempts
   - **HARD** → Player gets 5 attempts
3. Loop until the player runs out of attempts:
   - Prompt the player to enter a guess
   - Decrease the remaining attempts by 1
   - Check the guess:
     - ✅ If correct → Print success message and end the game
     - 📈 If too high → Ask the player to guess lower
     - 📉 If too low → Ask the player to guess higher
4. If the player uses all attempts without guessing correctly → Print a failure message

---

## 🚀 How to Run

```bash
python number_guessing_game.py

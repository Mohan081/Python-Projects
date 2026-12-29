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



## Project - 2:  📈 Higher or Lower Game


A simple and fun follower-count guessing game built with Python.

---

## 📝 Description

This is a Higher or Lower game where the player compares two randomly selected accounts and guesses which one has **more followers**. Each correct guess increases the player's score and carries the second account forward into the next round until a wrong guess ends the game.

---

## ✨ Features

- Random account selection from a dataset (`resource.data`)
- Displays each account's **name**, **description**, and **country**
- ASCII art branding (`logo` and `vs`) loaded from `resource.py`
- Case-insensitive input handling (`A` or `B`)
- Live score tracking and automatic screen clearing between rounds
- Tie handling → Ties default to **A** as the higher choice

---

## 🧠 Algorithm

1. Select a random account as **Option A** and initialize the player's `score` to `0`.
2. Loop while the player's guess matches the higher account:
   - Display the game logo, current score, and details for **Option A**.
   - Display the `VS` graphic, pick a random account for **Option B**, and show its details.
   - Convert both follower counts to integers and determine the higher account:
     - If `followers_a >= followers_b` → Correct answer is **A**
     - Otherwise → Correct answer is **B**
   - Ask the player to guess (`A` or `B`).
   - Check the player's answer:
     - ✅ If correct → Increase `score` by `1`, move **Option B** to **Option A**, and clear the terminal screen
     - ❌ If wrong → Display `"You Lost."` along with the **Final Score** and end the game

---


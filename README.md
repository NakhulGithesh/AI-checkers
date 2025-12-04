# Checkers AI Project

This repository contains two Python-based Checkers (Draughts) game implementations using **Pygame**:

1. **`Uninformed_checker's.py`** – Player vs. Random AI (no strategic planning, moves selected randomly with slight preference for captures).
2. **`informed_checker's.py`** – Player vs. AI using **Minimax with Alpha-Beta Pruning** and **optional Q-learning** for adaptive play.

---

## 🎯 Features

### Common Features

* 8x8 checkers board with standard rules.
* King promotion when reaching the opponent's baseline.
* Turn-based gameplay (Human vs AI).
* Piece captures by jumping over opponents.
* Graphical interface built with **Pygame**.
* Win detection and game-over screens.

---

### **1. Uninformed AI** (`Uninformed_checker's.py`)

* **Opponent Logic:** Makes random valid moves, with \~90% preference for jumps if available.
* **UI Elements:**

  * Sidebar showing current player, piece counts, and controls.
  * Restart & Quit buttons.
  * Game-over screen with restart/quit options.
* **Target Audience:** Beginners in AI — showcases baseline, non-strategic AI.

---

### **2. Informed AI** (`informed_checker's.py`)

* **Opponent Logic:**

  * **Minimax Algorithm** with Alpha-Beta Pruning for optimal moves up to a set depth.
  * Optional **Q-learning**-based AI that improves over time by self-play.
* **Evaluation Function:** Considers piece advantage and king advantage.
* **Training Option:** `train_ai()` function allows reinforcement learning by playing against a random opponent.
* **Target Audience:** Learners interested in **game theory**, **heuristic evaluation**, and **reinforcement learning**.

---

## 📦 Requirements

Install dependencies via pip:

```bash
pip install pygame numpy
```

---

## 🚀 How to Run

### **Uninformed AI Version**

```bash
python Uninformed_checker's.py
```

### **Informed AI Version**

```bash
python informed_checker's.py
```

---

## 🎮 Controls

* **Mouse Click** → Select and move pieces.
* **Restart Button** → Restart the game.
* **Quit Button** → Exit the game.
* **Keyboard Shortcuts:**

  * `R` → Restart
  * `Q` / `Esc` → Quit

---

## 🧠 AI Details

### Minimax with Alpha-Beta Pruning

* **Depth:** Configurable (default 3).
* **Heuristic:** Piece count difference + weighted king count.
* **Optimizations:** Alpha-Beta pruning to skip unnecessary branches.

### Q-Learning AI

* **State Representation:** Encoded board layout with piece positions and king status.
* **Reward System:** Positive reward for wins, negative for losses, neutral otherwise.
* **Exploration vs Exploitation:** Controlled by `epsilon` parameter.

---

## 📂 File Structure

```
.
├── informed_checker's.py       # Checkers with Minimax & Q-learning AI
├── Uninformed_checker's.py     # Checkers with random move AI
└── README.md                   # Project documentation
```

---

## 🛠 Future Improvements

* Add difficulty settings by adjusting AI depth or exploration rate.
* Enhance Q-learning reward shaping for more nuanced strategies.
* Implement move animations for smoother gameplay.
* Online multiplayer support.

---

## 📜 License

This project is released under the MIT License. You are free to use, modify, and distribute it.

# Snake AI — Reinforcement Learning from Scratch

A Snake game built from scratch with Python and Pygame, trained to play on its own using **Q-Learning** and a **Deep Q-Network (DQN)** in PyTorch.

Instead of hardcoding rules, the snake learns by trial and error—exploring the grid, earning rewards for eating food and moving smartly, and avoiding walls and itself.

---

## What's Inside

```text
Snake AI/
├── game/               # Snake, food, and core Pygame loop
│   ├── snake.py
│   ├── food.py
│   └── game.py
├── environment/        # RL environment wrapper, state, and rewards
│   ├── state.py        # 11-feature state (danger, direction, food)
│   ├── rewards.py      # Food, collision, and distance/danger shaping
│   └── snake_env.py
├── agent/              # Q-Learning and DQN agents
│   ├── q_agent.py      # Tabular Q-Learning agent
│   ├── model.py        # LinearQnet (PyTorch neural network)
│   ├── memory.py       # Experience replay buffer
│   ├── trainer.py      # Bellman update + target network training
│   └── agent.py        # DQNAgent
├── training/           # Training and evaluation scripts
│   ├── train.py        # Train Q-Learning agent
│   ├── train_dqn.py    # Train DQN agent
│   └── evaluate.py     # Watch the trained AI play in Pygame
├── models/             # Saved model weights (best_model.pth)
├── plots/              # Saved training charts
├── experiments.ipynb   # Hyperparameter & reward shaping experiments
└── main.py             # Play the Snake game yourself
```

---

## How the AI Sees & Learns

- **Grid:** 600×600 window with 20×20 cells (30×30 grid).
- **Actions:** `0` (straight), `1` (turn right), `2` (turn left).
- **State (11 features):**
  - Danger straight, right, left
  - Current direction (up, down, left, right)
  - Food position relative to head (up, down, left, right)
- **Rewards:**
  - Eat food: `+100`
  - Crash (wall or self): `-100`
  - Step penalty: `-0.1`
  - Moving closer / farther from food: `+1.0` / `-1.0`
  - Next cell safe / dangerous: `+0.5` / `-2.0`

### How Learning Works

Both agents start by exploring randomly and gradually shift to using what they've learned as `epsilon` decays (**epsilon-greedy**):

- **Q-Learning (`q_agent.py`):** Stores a lookup table (`q_table`) mapping each 11-feature state to scores for the 3 actions. After every step, it updates the table using the Bellman equation based on the reward received and the best future score from the next state.
- **Deep Q-Network (`agent.py`, `model.py`, `trainer.py`, `memory.py`):** Replaces the lookup table with a PyTorch neural network (`11 → 256 → 3`) that predicts Q-values. It saves past moves in a **replay memory** and trains on random mini-batches after each game, while a separate **target network** (synced every 10 iterations) keeps target values steady during training.

---

## How to Run

Play the game yourself with arrow keys:
```bash
python main.py
```

Train the Q-Learning agent:
```bash
python -m training.train
```

Train the DQN agent (saves the best weights to `models/best_model.pth`):
```bash
python -m training.train_dqn
```

Watch the trained DQN play in Pygame:
```bash
python -m training.evaluate
```

To compare different batch sizes, epsilon decay rates, and reward shaping runs, open and run [experiments.ipynb](experiments.ipynb).

---

## Experiment Highlight

Adding distance and danger shaping (`+1 / -1` for moving toward/away from food and `+0.5 / -2` for safe/dangerous next cells) boosted the DQN agent to a **best score of 70** and a **last-100 iterations average of 30.70** with the **peak score of 76** across all experiments.

# 🐍 Snake AI — Reinforcement Learning from Scratch

An AI-powered Snake game built from scratch using Python, Pygame, and Reinforcement Learning.

The goal of this project is to develop an autonomous Snake-playing agent that learns to navigate the game, collect food, avoid collisions, and maximize its score through trial and error.

Rather than hardcoding movement strategies, the agent will learn optimal behavior through interaction with its environment, using rewards, penalties, and experience.

This project explores two reinforcement learning approaches: **Q-Learning** and **Deep Q-Networks (DQN)**, allowing us to understand how traditional reinforcement learning can evolve into deep reinforcement learning.

---

## 🎯 Project Objectives

- Build a complete Snake game environment from scratch.
- Implement an autonomous agent capable of playing Snake.
- Understand and implement fundamental Reinforcement Learning concepts.
- Train an agent using Q-Learning.
- Extend the learning system using Deep Q-Networks (DQN).
- Compare the performance of traditional and deep reinforcement learning approaches.
- Visualize the agent's learning progress and gameplay.
- Develop a standalone application that allows users to watch and interact with the trained AI.

## 🧠 Learning Approaches

### 1. Q-Learning

The first implementation will use traditional Q-Learning.

The agent will learn the value of taking different actions in different states using a Q-table.

Key concepts:
- State and action representation
- Rewards and penalties
- Q-values
- Bellman equation
- Learning rate and discount factor
- Exploration vs. exploitation
- Epsilon-greedy strategy

### 2. Deep Q-Network (DQN)

The second implementation will replace the Q-table with a neural network.

The network will approximate Q-values and learn which actions are most beneficial in a given state.

Key concepts:
- Neural networks
- Experience replay
- Target networks
- Loss functions
- Backpropagation
- Gradient-based optimization
- Exploration strategies

The objective is to compare both approaches in terms of learning efficiency, stability, and gameplay performance.

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pygame | Game development and visualization |
| NumPy | Numerical computations |
| PyTorch | Neural network and DQN implementation |
| Matplotlib | Training graphs and performance visualization |

## 🎮 Game Environment

The game will use a grid-based environment in which the agent interacts with the Snake game.

**Initial game configuration:**

| Parameter | Value |
|---|---|
| Window size | 600 × 600 pixels |
| Grid cell size | 20 × 20 pixels |
| Grid dimensions | 30 × 30 |
| Initial FPS | 10 |
| Action space | Straight, Left, Right |

### State Representation

The initial DQN agent will receive an 11-feature state representation:

- Danger straight
- Danger right
- Danger left
- Moving left
- Moving right
- Moving up
- Moving down
- Food left
- Food right
- Food up
- Food down

### Reward System

An initial reward configuration will be used:

| Event | Reward |
|---|---:|
| Eating food | +10 |
| Collision with wall | -10 |
| Collision with itself | -10 |
| Normal movement | -0.01 |

These values may be adjusted through experimentation to improve training behavior.

## 🏗️ Project Architecture

```text
Snake-AI/
│
├── game/
│   ├── __init__.py
│   ├── snake.py
│   ├── food.py
│   └── game.py
│
├── environment/
│   ├── __init__.py
│   ├── snake_env.py
│   ├── state.py
│   └── rewards.py
│
├── agent/
│   ├── __init__.py
│   ├── model.py
│   ├── trainer.py
│   ├── agent.py
│   └── memory.py
│
├── training/
│   ├── __init__.py
│   ├── train.py
│   ├── evaluate.py
│   └── plot_results.py
│
├── models/
│   └── best_model.pth
│
├── logs/
│
├── main.py
├── requirements.txt
└── README.md
```

*The architecture will evolve as development progresses.*

## 🚀 Development Roadmap

The project will be developed incrementally:

- [ ] **Phase 1:** Set up the development environment and Pygame window.
- [ ] **Phase 2:** Implement the complete Snake game engine.
- [ ] **Phase 3:** Develop the RL-compatible game environment.
- [ ] **Phase 4:** Implement state, action, and reward representations.
- [ ] **Phase 5:** Implement the Q-Learning algorithm.
- [ ] **Phase 6:** Train and evaluate the Q-Learning agent.
- [ ] **Phase 7:** Implement the DQN neural network.
- [ ] **Phase 8:** Implement experience replay and target networks.
- [ ] **Phase 9:** Train and evaluate the DQN agent.
- [ ] **Phase 10:** Compare Q-Learning and DQN performance.
- [ ] **Phase 11:** Develop the final AI gameplay application.

## 📊 Performance Evaluation

The agent's performance will be evaluated using:

- Average score across multiple episodes.
- Maximum score achieved.
- Average survival time.
- Food collected per episode.
- Number of episodes required to improve.
- Training loss and learning stability.

Training progress will be visualized using graphs to understand how the agent improves over time.

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- VS Code or any Python-compatible IDE

### 1. Clone the repository

```bash
git clone <repository-url>
cd Snake-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
.\venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

*Note: Installation and execution instructions will be updated as individual components are implemented.*

## 🔮 Future Enhancements

Potential extensions after completing the core project:

- Human vs AI gameplay.
- Watch AI training in real time.
- Save and load trained models.
- Adjustable training speed.
- Training statistics dashboard.
- Experiment with different state representations.
- Reward-function optimization.
- Compare different neural network architectures.
- Experiment with additional reinforcement learning algorithms.

## 📚 Learning Outcomes

Through this project, the aim is to gain practical experience with:

- Reinforcement Learning fundamentals.
- Q-Learning and Deep Q-Learning.
- Neural network implementation using PyTorch.
- Designing custom game environments.
- Agent-environment interaction.
- Model training and evaluation.
- Experimentation and performance optimization.

## 📌 Project Philosophy

This project is being developed with a learning-first, implementation-from-scratch approach.

The objective is not simply to produce an AI that plays Snake, but to understand how an intelligent agent learns, makes decisions, evaluates outcomes, and improves through experience.

**Built to learn. Trained to improve. 🐍**

---

*Project status: In Development*
# Autonomous Intelligent Agents — 1st Project
## Pac-Man — a reactive approach

**Departamento de Engenharia Informática · 2026/2027 · Prof. João Macedo**

> **Academic integrity.** Fraud is a serious lack of ethics and unacceptable for a higher-education student. Any attempt at fraud cancels the practical component for both the facilitator and the perpetrator, regardless of any further disciplinary action under current legislation. Non-original material must be explicitly cited. If you use AI tools (e.g., ChatGPT), you must clearly specify every aspect in which the tool was involved. During the defense you must show a deep understanding of any tool-generated content, and this will be evaluated.

---

## 1. Introduction

Pac-Man is a popular arcade game, originally released by Namco in the early 1980s. The player controls Pac-Man (a round, yellow character) through a maze containing food pellets and four ghosts. The goal is to eat all the food without being caught. There are also four special, larger pellets (**Power Pellets**) that let Pac-Man eat the ghosts for a short time.

**Your task:** model and implement a **reactive controller** for Pac-Man that achieves the highest possible score with a **single life**.

---

## 2. Project description

The main objective is to gain skills in the analysis, development, implementation and testing of **production systems** for controlling autonomous agents, using Pac-Man as the learning platform.

### 2.1 Environment

- A 2D grid-based world.
- Each cell may contain a food pellet, an obstacle, or be a passage / intersection of passages.
- Pellets are either **normal** (score only) or **Power Pellets** (allow Pac-Man to eat ghosts).

### 2.2 Ghosts

Each ghost has a nickname, colour and behaviour: **Inky, Blinky, Pinky, Clyde**. Behaviour has two phases: **chase** and **frightened**.

**Chase mode (ghost-specific):**

| Ghost | Behaviour |
|---|---|
| **Inky** | Most erratic — picks a random direction at every decision. |
| **Blinky** | Moves toward Pac-Man's current position, choosing the direction that minimises the distance to him. |
| **Pinky** | Ambusher — moves toward the cell **4 cells ahead** of Pac-Man to intercept him. |
| **Clyde** | If **more than 5 cells** away from Pac-Man, moves toward him; otherwise moves randomly. |

- In chase mode, ghosts **cannot reverse direction** (cannot pick the opposite of their current direction).

**Frightened mode (shared):**

- Activated as soon as Pac-Man eats a Power Pellet.
- Ghosts flash white/blue and move to **maximise their distance** from Pac-Man: for each adjacent cell they compute the distance to Pac-Man and pick the direction that maximises it.
- An eaten ghost returns to its base, stops being frightened and resumes chasing.

### 2.3 Pac-Man

- Normally player-controlled; in this project he is **autonomous**.
- The level is complete when Pac-Man eats **all the pellets**.
- Score increases when pellets, Power Pellets or ghosts are eaten.
- Secondary objective: finish with the **highest possible score**.

---

## 3. Tasks

Develop the **production system** that models Pac-Man's behaviour.

### Setup

- Download the project from **UCStudent** and study the code deeply — it will be used for **all assignments**.
- Developed and tested in **Python 3.10**. Anaconda is recommended for a clean environment.
- Requires the **Pygame** module.

### Code base (four files)

#### `pacman.py` — starts simulations

Agent policies are passed to the simulator as parameters. Pac-Man has a single policy; each ghost needs two (chase and frightened), passed as lists in the order `'Blinky', 'Pinky', 'Inky', 'Clyde'`.

For this project, **comment out the Test section (lines 9–12) and uncomment the TP1 section (lines 15–21)**.

```python
import game_engine
import agents
import numpy as np

if __name__ == "__main__":
    # ghost order: 'Blinky', 'Pinky', 'Inky', 'Clyde'

    # ---Test---
    pacman_policy = agents.keyboard_controller  # use the arrow keys to control pacman
    ghost_policies = [agents.random_walk for _ in range(4)]
    frightened_ghost_policies = [agents.random_walk for _ in range(4)]
    game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')

    # ---TP1---
    # scores = np.zeros(100)
    # for i in range(100):
    #     pacman_policy = agents.pacman_reactive_agent
    #     ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent]
    #     frightened_ghost_policies = [agents.run_away_from_pacman for _ in range(4)]
    #     scores[i] = game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
    # print("Average score: ", np.mean(scores), " Standard deviation: ", np.std(scores))
```

#### `agents.py` — policies of all agents

Every policy receives the **agent** executing it and the **game state** (a dictionary holding most/all relevant simulation objects):

- `grid` — 2D list with the state of each cell (wall, pellet, power pellet or empty).
- `grid_size` — tuple with the shape of `grid`.

Example random-walk policy:

```python
def random_walk(agent, game_state):
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    directions = game_engine.get_valid_directions((agent['x'], agent['y']), grid, grid_size)
    if len(directions) > 1 and agent['direction'] is not None and game_engine.opposite_direction(agent['direction']) in directions:
        directions.remove(game_engine.opposite_direction(agent['direction']))

    agent['direction'] = random.choice(directions)
```

Assigning `agent['direction']` is effectively executing an action — the engine will try to move the agent that way.

**Write your agent here:**

```python
##---TP1---

def pacman_reactive_agent(game_state):
    ##TODO: Implement the reactive agent
    pass
```

**Pac-Man's actions (already implemented):**

```python
# ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state, 'up')

def down(game_state):
    game_engine.set_pacman_direction(game_state, 'down')

def left(game_state):
    game_engine.set_pacman_direction(game_state, 'left')

def right(game_state):
    game_engine.set_pacman_direction(game_state, 'right')
```

#### `pacman_perceptions.py` — Pac-Man's perceptions

Example: `ghost_up` returns `True` if there is a ghost at most `range` cells above Pac-Man with no wall between them.

```python
def ghost_up(game_state, range=1):
    pacman = game_state['pacman']

    visibility = 0
    while (visibility < range):
        ## check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True

        visibility += 1
    return False
```

- Study this file and **use the provided perceptions** in your agent.
- If they are not enough, you **may define your own**, justifying your choices.

#### `game_engine.py` — simulation

- **Do not modify** this file (except the FPS/VISUALISE constants, see below).
- Contains useful helpers, e.g. `manhattan_distance` and `opposite_direction`.

### 3.1 Agent modelling

Model the Pac-Man agent as a **production system**:

1. Describe its intended behaviour in **natural language**.
2. Define its **perceptions**, **actions** and **production system** (rules).
3. The agent must exhibit **deterministic** behaviour.

### 3.2 Agent implementation

- Implement it so that it **faithfully reproduces** your production system.
- Test, and if necessary revise model and implementation until performance is good.
- The mark is **not proportional to score**, but aim for the best agent possible.
- **Document the process:** the report must show the **initial and intermediate** agent models, with description, justification and **average scores** for each.
- The game is stochastic: run each agent **multiple times (100 recommended)**.
- To speed up tests, in `game_engine.py` comment out lines 10–11 and uncomment lines 13–14 (changes `FPS` and `VISUALISE` — turns off the visual interface and removes the FPS cap).
- Remember: comment the Test section of `pacman.py` and uncomment the TP1 section.

---

## 4. Submission

- **Groups of two.**
- **Due: 8 December 2026**, via **InforEstudante** only. No late submissions or other submission methods accepted.

**Deliverables:**

- [ ] Modified code with the reactive agent implementation.
- [ ] Brief report (**max. 10 pages**) containing:
  - [ ] Description of the behaviour
  - [ ] Definition of perceptions and actions
  - [ ] The production system
  - [ ] Initial and intermediate models with justification and average scores
  - [ ] Brief performance analysis using data from **at least 30 simulations**
  - [ ] Declaration of any AI-tool use

---

## 5. References

1. Ernesto Costa, Anabela Simões — *Inteligência Artificial: Fundamentos e Aplicações*
2. Stuart Russell, Peter Norvig — *Artificial Intelligence: A Modern Approach*

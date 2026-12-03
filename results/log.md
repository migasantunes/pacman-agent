# Log of changes
Ran a full random agent benchmark to keep as one of the baselines `random.csv`

> All benchmarks are run with `game_engine.FPS = 0` and `game_engine.VISUALISE = False`. Each run's results are saved to `results/<version>.csv` and the summary line to `results/benchmarks.csv`

## Version 0

First production system: a simple baseline using only the provided perceptions. Later versions are compared against it.

### Priorities

1. **Hunt**: if a frightened ghost is close and in a straight line, go towards it to eat it
2. **Flee**: if a ghost is close and in a straight line, run in the opposite direction
3. **Eat**: if there's a pellet in the next cell, eat it. If not, but a pellet is visible further away in a straight line, go towards it
4. **Wander**: if nothing interesting is visible, take the first free direction

### Perceptions

All provided perceptions, no new ones. The ranges are passed where each perception is called, and the defaults in `pacman_perceptions.py` stay at 1.

| Perception | Meaning |
|---|---|
| `wall_d` | The next cell in direction `d` is a wall |
| `ghost_d(5)` | Any ghost (frightened or not) up to 4 cells away in direction `d`, with no wall in between |
| `ghost_frightened_d(6)` | A frightened ghost up to 5 cells away in direction `d`, with no wall in between |
| `dot_d(2)` | A pellet or power pellet in the next cell in direction `d` |
| `dot_d(10)` | A pellet or power pellet up to 9 cells away in direction `d`, with no wall in between |

### Actions

`up`, `left`, `down`, `right`: each one sets the direction Pac-Man moves in. If that direction is a wall, the engine ignores the action and Pac-Man keeps his current direction.

### Production system

- `d` is a direction. Within each rule, directions are always tested in the order **up > left > down > right**, so ties are broken deterministically
- `opposite(d)` is the direction opposite `d`. `wall_opposite(d)` is not a new perception, just `wall_d` applied to `opposite(d)`
- Rules are checked from 1 to 5, and the first one whose condition is true decides the action

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `ghost_frightened_d(6)` | `d` | A frightened ghost is in sight, go towards it |
| R2 | `ghost_d(5)` and not `wall_opposite(d)` | `opposite(d)` | A ghost is close, go the opposite way if that way is open |
| R3 | `dot_d(2)` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` | `d` | A pellet is visible further away, go towards it |
| R5 | not `wall_d` | `d` | Default: first direction without a wall |


## Version 0.1

### Perceptions

Added a new perception `moving_d` to know the direction Pac-Man is currently moving in. This is used to avoid going back and forth and getting stuck in loops.

### Production system

Changed rule R5 to also check that the direction is not opposite to the current moving direction.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R5 | not `wall_d` and not `moving_opposite(d)` | `d` | Default: first direction without a wall and not opposite to the current moving direction |

## Version 1 - Survival

Replaced the straight-line flee rule with a survival layer. A **dangerous ghost** is alive and not frightened, so frightened ghosts no longer make Pac-Man flee.

### Perceptions

| Perception | Meaning |
|---|---|
| `blocked_d` | The next cell in direction `d` is a wall or the ghost-house entrance |
| `next_cell_unsafe_d` | A dangerous ghost is on the next cell in direction `d`, or next to it, so it can step there this tick |
| `corridor_ghost_d` | Following the corridor in direction `d` up to the next junction (cell with 3+ exits): a dangerous ghost is inside it, or can reach the junction no later than Pac-Man. Ghost steps are counted the way ghosts move (never reversing), so a ghost facing away is not a threat. Stops Pac-Man from walking into traps |
| `safe_d` | Not `blocked_d`, not `next_cell_unsafe_d` and not `corridor_ghost_d` |
| `danger_ahead` | The current direction is open but not safe |

`ghost_d` and `wall_d` are no longer used.

### Production system

Hunting, eating and exploration keep their conditions, but each also requires `safe_d`. Two fallbacks were added for when no direction is safe.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `danger_ahead` and `safe_d` | `d` | Danger ahead, take the first safe direction |
| R2 | `ghost_frightened_d(6)` and `safe_d` | `d` | A frightened ghost is in sight, go towards it |
| R3 | `dot_d(2)` and `safe_d` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` and `safe_d` | `d` | A pellet is visible further away, go towards it |
| R5 | `safe_d` and not `moving_opposite(d)` | `d` | First safe direction that is not a reversal |
| F1 | not `blocked_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `blocked_d` | `d` | Never stand still |

## Version 1 - Eating

Added one eating rule before "pellet in the next cell". With the fixed direction order (up > left > down > right), R3 always picked the first direction with a pellet. At a junction with a pellet above, Pac-Man turned straight away even with pellets ahead, leaving corridors half eaten and isolated pellets behind that it later had to come back for (and often never found). The new rule makes Pac-Man finish the corridor it is already in, and only turn when there is no pellet ahead.

### Perceptions

No new perceptions. R3a uses `moving_d` (introduced in Version 0.1).

### Production system

Version 0.1 with R3a added before R3.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `ghost_frightened_d(6)` | `d` | A frightened ghost is in sight, go towards it |
| R2 | `ghost_d(5)` and not `wall_opposite(d)` | `opposite(d)` | A ghost is close, go the opposite way if that way is open |
| R3a | `dot_d(2)` and `moving_d` | `d` | A pellet is in the next cell in the current direction, keep going |
| R3 | `dot_d(2)` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` | `d` | A pellet is visible further away, go towards it |
| R5 | not `wall_d` and not `moving_opposite(d)` | `d` | First direction without a wall and not opposite to the current moving direction |

Also tested on v0.1 + R3a (not kept):
- R3a only if there is no ghost in line ahead (not `ghost_d(10)`): 189.49 ± 76.52; only 7 of 100 seeds changed, the early deaths stayed on the same seeds.
- R4 with `dot_d(28)` instead of `dot_d(10)`: 186.71 ± 78.59; 94 of 100 seeds identical.


## Final Version 1 - Survival + Eating

Merged Version 1 - Survival and Version 1 - Eating: the survival layer (`safe_d`, `danger_ahead` and the two fallbacks) plus R3a. R3a also requires `safe_d`, like the other rules.

### Production system

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `danger_ahead` and `safe_d` | `d` | Danger ahead, take the first safe direction |
| R2 | `ghost_frightened_d(6)` and `safe_d` | `d` | A frightened ghost is in sight, go towards it |
| R3a | `dot_d(2)` and `moving_d` and `safe_d` | `d` | A pellet is in the next cell in the current direction, keep going |
| R3 | `dot_d(2)` and `safe_d` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` and `safe_d` | `d` | A pellet is visible further away, go towards it |
| R5 | `safe_d` and not `moving_opposite(d)` | `d` | First safe direction that is not a reversal |
| F1 | not `blocked_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `blocked_d` | `d` | Never stand still |

### Results

226.64 ± 46.64, win rate 1%
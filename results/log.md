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

## Benchmark

| Version | Win rate | Avg score | Std | Commit |
|---|---|---|---|---|
| random | 0.0 | 95.88 | 87.51 | `0d2ff35` |
| v0 | 0.0 | 99.29 | 24.61 | `dd46fd8` |
| v0.1 | 0.0 | 194.50 | 53.78 | `bbb8c19` |


## Version 1 - Eating

Added one eating rule before "pellet in the next cell". With the fixed direction order (up > left > down > right), R3 always picked the first direction with a pellet. At a junction with a pellet above, pacman turned straight away even with pellets ahead, leaving corridors half eaten and isolated pellets behind that it later had to come back for (and often never found). The new rule makes pacman finish the corridor it is already in, and only turn when there is no pellet ahead.

### Perceptions
No new perceptions.

### Production system
R3a added before R3. R3a uses moving_d.

| Rule | Condition | Action | Description |
| --- | --- | --- | --- |
| R1 | danger_ahead and safe_d | d | Danger ahead, take the first safe direction |
| R2 | ghost_frightened_d(6) and safe_d | d | A frightened ghost is in sight, go towards it |
| R3a | dot_d(2) and moving_d and safe_d | d | A pellet is in the next cell in the current direction, keep going |
| R3 | dot_d(2) and safe_d | d | A pellet is in the next cell, eat it |
| R4 | dot_d(10) and safe_d | d | A pellet is visible further away, go towards it |
| R5 | safe_d and not moving_opposite(d) | d | First safe direction that is not a reversal |
| F1 | not blocked_d and not next_cell_unsafe_d | d | No safe direction, at least survive this step |
| F2 | not blocked_d | d | Never stand still |

Also tested on v0.1 + R3a (not kept):
- R3a only if there is no ghost in line ahead (not ghost_d(10)): 189.49 ± 76.52 on v0.1; only 7 of 100 seeds changed, the early deaths stayed on the same seeds.
- R4 with dot_d(28) instead of dot_d(10): 186.71 ± 78.59 on v0.1; 94 of 100 seeds identical.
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
| R1 | `ghost_frightened_d(6)` | `d` | A frightened ghost is in sight, go towards it |
| R2 | `ghost_d(5)` and not `wall_opposite(d)` | `opposite(d)` | A ghost is close, go the opposite way if that way is open |
| R3 | `dot_d(2)` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` | `d` | A pellet is visible further away, go towards it |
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

## Version 1.1

Replaying the won game (seed 18) showed two problems with `corridor_ghost_d`:
- It looked at every ghost on the map, even ones Pac-Man could not see. The race assumes the worst case (any non-reversing route), so it gave false alarms. In seed 18, Pinky could reach the far junction in time but would not actually have gone there.
- It did not know about power pellets. Pac-Man went up and down next to a power pellet with ghosts behind him, because the corridor towards the pellet was marked as a trap.

### Perceptions

Only `corridor_ghost_d` changed. It now uses a **local view**:

| Perception | Meaning |
|---|---|
| `corridor_ghost_d` | Following the corridor in direction `d` up to the next junction: any dangerous ghost in the corridor (junction included) is a danger. At the junction, Pac-Man also sees the first cell of each branch and the straight line past it in the same direction; a ghost there is a danger unless it is moving away from the junction. If a power pellet is reached before any ghost is seen, the corridor is an escape (not dangerous) |

The rules are the same as Final Version 1.

### Variants tested (seeds 1–100, not kept)

| Variant | Avg score | Std | Wins |
|---|---|---|---|
| Full race (Final Version 1) | 226.64 | 46.64 | 1 |
| Full race + power-pellet escape | 230.01 | 37.49 | 4 |
| Local view, no power-pellet escape | 220.22 | 53.51 | 6 |
| Local view + power-pellet escape + race past the junction | 220.72 | 55.14 | 2 |
| Local view + power-pellet escape + ignore ghosts moving away inside the corridor | 227.61 | 49.81 | 5 |
| **Local view + power-pellet escape (kept)** | **226.07** | **52.05** | **6** |

We kept the local view with the power-pellet escape because it wins the most games and Pac-Man only reacts to ghosts it can see. "Full race + power-pellet escape" had the best mean and std, but it relies on ghosts anywhere on the map. The race past the junction and the direction check inside the corridor added complexity with no gain.

## Version 2 - Hunting

Frightened ghosts move at Pac-Man's speed and cannot turn back. A frightened ghost moving away from Pac-Man can never be caught, while one moving towards Pac-Man can almost never escape (only if it turns into a side corridor at a junction before they meet). R2 used to chase any frightened ghost in sight, including the ones moving away.

### New perception

| Perception | Meaning |
|---|---|
| `frightened_approaching_d` | A frightened ghost is in a straight line in direction `d` (up to 5 cells, no wall in between) and is moving towards Pac-Man |

### Production system

R2 changed. All other rules are the same as Version 1.1.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R2 | `frightened_approaching_d` and `safe_d` | `d` | A frightened ghost is coming towards Pac-Man, go and eat it |

### Results (seeds 1–100)

| Version | Avg score | Std | Wins |
|---|---|---|---|
| Version 1.1 | 226.07 | 52.05 | 6 |
| **Version 2 - Hunting** | **224.35** | **51.58** | **12** |

78 of 100 games are identical. Not chasing ghosts that move away lets Pac-Man finish the maze more often (twice the wins); in a few games it misses a ghost it would have eaten, so the mean drops slightly. **Kept**, because it doubles the wins.

### Variants tested (not kept)

| Variant | Avg score | Wins | Why not kept |
|---|---|---|---|
| R2a (chase approaching ghosts first) + old R2 | 226.07 | 6 | Identical to Version 1.1 in all 100 games: R2a never changed a decision |
| `frightened_approaching_d` range 4 | 222.80 | 8 | Fewer wins and lower mean |
| `frightened_approaching_d` range 8 | 226.00 | 9 | Fewer wins |
| `frightened_approaching_d` range 12 | 227.60 | 8 | Fewer wins |
| Go for a visible power pellet when a dangerous ghost is near (6 or 10 cells, or in sight) | 224.35 | 12 | No effect |
| Don't eat power pellets when there is no danger (save them) | 224.35 | 12 | No effect |
| Only chase if at least 3, 6 or 10 frightened steps remain (`scared_ghosts_steps`) | 224.35 | 12 | No effect |

- **Power pellets:** in this map they sit in corridors full of normal pellets, so Pac-Man eats them on the way anyway, and the straight-line perceptions almost always see a normal pellet in the same direction. `corridor_ghost_d` (Version 1.1) already treats a power pellet as an escape.
- **Frightened steps left:** R2 only chases ghosts coming towards Pac-Man within 5 cells, so they meet in 2–3 steps. The frightened mode practically never ends before that.

## Version 2 - Exploration

A diagnostic run of v1.1 showed that the exploration layer was the main weakness
Pac-Man mostly died while wandering through cleared corridors looking for the last pellets.

### Memory

Pac-Man keeps **one coordinate**, `pellet_memory`: the last pellet he saw but did not take.
Whenever R1–R4 decide the move, look at the other directions and store the first pellet seen there. 
The memory is **dynamic**, meaning a new pellet always replaces the old one

### Perceptions

| Perception | Meaning |
|---|---|
| `visible_pellet_d` | Position of the nearest pellet seen in a straight line in direction `d` |
| `open_length_d` | Number of open cells in a straight line in direction `d` |
| `centre_order` | Tie-break order while exploring |
| `can_wander_d` | `safe_d` and not `moving_opposite(d)` |
| `towards_memory_d` | A pellet is in memory and `d` is the `can_wander_d` direction whose next cell is closest to it. Ties: `centre_order` |
| `longest_corridor_d` | `d` is the `can_wander_d` direction with the largest `open_length_d`. Ties: `centre_order` |

### Production system

R1–R4 are the same as Version 1.1, but their action also updates the memory. R5 is replaced by R5m and a new R5.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `danger_ahead` and `safe_d` | `d` + remember | Danger ahead, take the first safe direction |
| R2 | `ghost_frightened_d(6)` and `safe_d` | `d` + remember | A frightened ghost is in sight, go towards it |
| R3a | `dot_d(2)` and `moving_d` and `safe_d` | `d` + remember | A pellet is in the next cell in the current direction, keep going |
| R3 | `dot_d(2)` and `safe_d` | `d` + remember | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` and `safe_d` | `d` + remember | A pellet is visible further away, go towards it |
| R5m | `towards_memory_d` | `d` | A pellet is in memory, go the way that gets closest to it |
| R5 | `longest_corridor_d` | `d` | Go the way with the longest open straight line (ties: towards the centre, vertical first) |
| F1 | not `blocked_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `blocked_d` | `d` | Never stand still |

### Variants tested

"Longest" means taking the direction with the longest open straight line. Close variants were compared on 500 seeds.

| Variant | Seeds | Avg score | Std | Win rate |
|---|---|---|---|---|
| Sticky memory (first skipped pellet, kept until eaten) | 100 | 232.66 | 46.25 | 6% |
| Dynamic memory (latest skipped pellet) | 100 | 233.70 | 56.91 | 12% |
| Longest | 500 | 247.61 | 45.09 | 20.0% |
| Longest + centre (horizontal first) | 500 | 252.62 | 45.36 | 19.8% |
| Longest + centre (horizontal first) + memory | 500 | 221.85 | 60.19 | 25.6% |
| **Longest + centre (vertical first) + memory (kept)** | 500 | **253.97** | **48.04** | **33.0%** |
| **Longest + centre (vertical first) + memory (kept)** | 100 | **244.80** | **60.46** | **32%** |

The kept version has the best average and the best win rate. 

## Final Version 2 - Exploration + Hunting

Merged Version 2 - Exploration and Version 2 - Hunting: the exploration layer (pellet memory, R5m and the new R5) plus the new R2 (`frightened_approaching_d`). R2 also updates the memory, like the other rules R1–R4.

### Production system

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `danger_ahead` and `safe_d` | `d` + remember | Danger ahead, take the first safe direction |
| R2 | `frightened_approaching_d` and `safe_d` | `d` + remember | A frightened ghost is coming towards Pac-Man, go and eat it |
| R3a | `dot_d(2)` and `moving_d` and `safe_d` | `d` + remember | A pellet is in the next cell in the current direction, keep going |
| R3 | `dot_d(2)` and `safe_d` | `d` + remember | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` and `safe_d` | `d` + remember | A pellet is visible further away, go towards it |
| R5m | `towards_memory_d` | `d` | A pellet is in memory, go the way that gets closest to it |
| R5 | `longest_corridor_d` | `d` | Go the way with the longest open straight line (ties: towards the centre, vertical first) |
| F1 | not `blocked_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `blocked_d` | `d` | Never stand still |

## Version 2.1

After a diagnostic run of Final Version 2, we noticed that Pac-Man sometimes left a pellet behind at the entrances of short side branches and never came back for it. The new rule R3s fixes this.

### Production system

New rule R3s, before R3a. All other rules are the same as Final Version 2.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R3s | `dot_d(2)` and not `moving_d` and `open_length_d` ≤ 2 and `safe_d` | `d` + remember | A pellet is at the entrance of a short side branch (2 cells or less), clean it now instead of leaving it behind |

R3s only decides the turn into the branch, the normal eating rules then take Pac-Man through the passage and out the other side.

### Variants tested (branch length k, on Final Version 2)

| Variant | Seeds | Avg score | Std | Win rate |
|---|---|---|---|---|
| Final Version 2 (no R3s) | 500 | 253.71 | 48.57 | 44.8% |
| R3s, k ≤ 1 | 500 | 253.71 | 48.57 | 44.8% |
| **R3s, k ≤ 2 (kept)** | 500 | **285.11** | **21.61** | **82.0%** |
| R3s, k ≤ 3 | 500 | 264.21 | 9.54 | 64.8% |
| R3s, k ≤ 4 | 500 | 236.67 | 17.79 | 18.6% |

- k ≤ 1 changes nothing: the map has no 1-cell side branches with pellets
- k ≤ 3 and k ≤ 4 also catch the normal 3–4 cell links between rows, so Pac-Man leaves rows half eaten (the problem R3a fixed)
- The value k = 2 was tuned on this map

## Version 3

### Bug fix

This new version is identical to Version 2.1, except for a bug fix in the perception `corridor_ghost_d`. 

The bug was that if there was only a corner, not a junction, the code would treat it as a straight line, meaning, that it had more vision then what alowed by us. With this vision Pac-Man would see a ghost in a corridor that it could not see in the game, and would avoid it.

The average score held, but the number of wins dropped significantly (79% -> 33%)

We are treating this bug fix as a new version intirely because it marks a fall in performance, derived from a bug fix, and we want to keep track of the performance of the agent with the corrected perception.

## Version 3.1

Pac-Man sees the first cell of every side opening along a straight line, but no perception used that cell for hunting. `frightened_approaching_d` only checks the straight line, so a frightened ghost about to enter the line from a side corridor was ignored, and Pac-Man walked past it.

Frightened ghosts cannot reverse. A frightened ghost on a side cell, moving into the line, has to enter the line. If the side cell is next to one of the first 3 cells of the line, Pac-Man meets it there and eats it. At 1–2 cells the catch is guaranteed. At 3 cells the ghost reaches the line one step earlier and can sometimes turn away. This is the same reasoning as Version 2 - Hunting, extended from the straight line to its side cells.

### New perception

| Perception | Meaning |
|---|---|
| `frightened_side_d` | A frightened ghost is on the first cell of a side opening (junction branch or corner) of one of the first 3 cells of the straight line in direction `d`, and is moving into the line |

### Production system

R2 changed. All other rules are the same as Version 3.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R2 | (`frightened_approaching_d` or `frightened_side_d`) and `safe_d` | `d` + remember | A frightened ghost is coming towards Pac-Man, in line or entering the line from a side cell, go and eat it |

### Results

| Version | Seeds | Avg score | Std | Win rate |
|---|---|---|---|---|
| Version 3 | 100 | 288.55 | 33.96 | 33% |
| Version 3 | 500 | 286.73 | 35.12 | 34.8% |
| **Version 3.1** | 100 | **312.17** | **12.01** | **95%** |
| **Version 3.1** | 500 | **312.10** | **14.85** | **92.8%** |

Pac-Man eats more ghosts, and each ghost eaten is one less dangerous ghost on the map during the frightened period, so he dies much less often. The win rate is back above Version 2.1 (79%), now with a perception that respects the vision rule.

### Variants tested (seeds 1–500, not kept)

| Variant | Avg score | Std | Win rate | Why not kept |
|---|---|---|---|---|
| `frightened_side_d` up to 6 cells | 312.16 | 16.54 | 92.2% | Same result, longer range |
| `frightened_approaching_d` range 10 or 30 | 286.86 / 287.21 | 34.52 / 34.40 | 19.6% / 20.0% | Fewer wins than Version 3 |
| v3.1 + pellet on a side cell (after R5m) + counter-clockwise exploration | 327.74 | | 94.4% | +1.6% wins for 2 more rules and 1 more perception. Not worth the extra complexity |

## Version 3.2

Before accepting Version 3.1, we removed each feature added since Version 0, one at a time, then in growing combinations (seeds 1–500). Two features turned out not to help anymore, so they were removed:

- **`corridor_ghost_d`**: `safe_d` is now only not `blocked_d` and not `next_cell_unsafe_d`. Its power-pellet escape and junction view go with it
- **`frightened_approaching_d` in R2**: R2 now only uses `frightened_side_d` (Version 3.1)

`ghost_not_moving_away` was removed, since only `corridor_ghost_d` used it. All other rules are the same as Version 3.1. R1 stays, but `danger_ahead` now only means a dangerous ghost is on or next to the next cell in the current direction.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R2 | `frightened_side_d` and `safe_d` | `d` + remember | A frightened ghost is entering the line from a side cell, go and eat it |

## Version 4

This is a reserve version. It is exactly the same as Version 3, but without memory. In case the use of memory for the coordinate is considered outside the rules.

## Version 4.1

Without memory, Pac-Man loses track of the pellets he skipped and, at the end of the game, wanders through cleared corridors looking for the last ones. Version 4.1 gives him two ways to find pellets using only what he sees.

- **R4s (new)**: if no pellet is in line, look at the first cell of every side opening along each line. If one has a pellet, go along that line (ties: towards the centre). This uses the same vision as before: the line plus the first cell of each side opening
- **R5**: with no pellet in sight, go towards the centre of the map (vertical first) instead of the longest corridor

### New perceptions

| Perception | Meaning |
|---|---|
| `pellet_side_d` | A pellet or power pellet on the first cell of a side opening of the straight line in direction `d` |
| `towards_side_pellet_d` | `d` is the first `can_wander_d` direction, in `centre_order`, with `pellet_side_d` |
| `towards_centre_d` | `d` is the first `can_wander_d` direction in `centre_order` |

`longest_corridor_d` is no longer used.

### Production system

| Rule | Condition | Action | Description |
|---|---|---|---|
| R1 | `danger_ahead` and `safe_d` | `d` | Danger ahead, take the first safe direction |
| R2 | `frightened_approaching_d` and `safe_d` | `d` | A frightened ghost is coming towards Pac-Man, go and eat it |
| R3s | `dot_d(2)` and not `moving_d` and `open_length_d` ≤ 2 and `safe_d` | `d` | A pellet is at the entrance of a short side branch, clean it now |
| R3a | `dot_d(2)` and `moving_d` and `safe_d` | `d` | A pellet is in the next cell in the current direction, keep going |
| R3 | `dot_d(2)` and `safe_d` | `d` | A pellet is in the next cell, eat it |
| R4 | `dot_d(10)` and `safe_d` | `d` | A pellet is visible further away, go towards it |
| R4s | `towards_side_pellet_d` | `d` | A pellet is on a side cell of a line, go along that line |
| R5 | `towards_centre_d` | `d` | Nothing in sight, go towards the centre of the map |
| F1 | not `blocked_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `blocked_d` | `d` | Never stand still |


### Each change alone and combined (on Version 4)

R4w is R4 with `dot_d(30)`: pellets seen in a straight line up to the wall, instead of 9 cells.

| Variant | Avg (1–100) | Win (1–100) | Avg (1–500) | Std (1–500) | Win (1–500) |
|---|---|---|---|---|---|
| Version 4 | 251.74 | 11% | 252.06 | 18.86 | 5.4% |
| R4w | 253.64 | 23% | 254.70 | 30.81 | 24.6% |
| R4s | 240.91 | 21% | 241.83 | 16.73 | 19.4% |
| R5 to the centre | 208.11 | 1% | 210.83 | 31.28 | 3.2% |
| R4w + R4s | 254.81 | 38% | 255.86 | 31.11 | 40.6% |
| R4w + R5 to the centre | 210.19 | 1% | 213.32 | 32.16 | 3.8% |
| **R4s + R5 to the centre (kept)** | **262.72** | **69%** | **262.56** | **16.51** | **64.8%** |
| R4w + R4s + R5 to the centre | 262.94 | 71% | 261.86 | 17.38 | 64.8% |

- R4s and R5 to the centre only work together. Going to the centre alone is worse than Version 4, and R4s alone is also worse
- Adding R4w on top gives the same win rate on 500 seeds (only +2% on the first 100), so it was not kept: one less change for the same result

## Version 4.2

Before accepting Version 4.1, we removed each feature added since Version 0, one at a time, then in growing combinations (seeds 1–500). Two features turned out not to help anymore, so they were removed:

- **R1** (danger ahead → first safe direction): every other rule already only takes a `safe_d` direction, so R1 is not needed
- **Junction view** in `corridor_ghost_d`: the corridor now ends at the junction. Pac-Man no longer looks at the junction's exits or the line past it

`danger_ahead` and `ghost_not_moving_away` were removed, since only these two features used them. All other rules are the same as Version 4.1.

## Version 5.1

Version 4.2 still used two pieces of information that Pac-Man cannot see from where he is, so they were removed:

- **Ghost house entrance** in `blocked_d`: its coordinates were written by hand for this map. On the map the entrance is an empty cell like any other, so Pac-Man cannot tell it apart. `blocked_d` now only means a wall
- **centre_order**: it used the map size and Pac-Man's position on it to know where the centre is. `towards_centre_d` is removed and the tie-break of `towards_side_pellet_d` is now the fixed order up, left, down, right

Without the centre, R5 goes back to the longest corridor, now with the fixed order as tie-break.

The coordinates of Pac-Man are now only used inside the perceptions, to know which cells he is seeing. The rules only receive true/false or corridor lengths, so if the map were shifted, every decision would be the same.

### Changed perceptions

| Perception | Meaning |
|---|---|
| `blocked_d` | The next cell is a wall |
| `towards_side_pellet_d` | `d` is the first `can_wander_d` direction, in the order up, left, down, right, with `pellet_side_d` |
| `longest_corridor_d` | `d` is the `can_wander_d` direction with the largest `open_length_d`. Ties: up, left, down, right |

`centre_order` and `towards_centre_d` were removed.

### Production system

R5 changed. All other rules are the same as Version 4.2.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R5 | `longest_corridor_d` | `d` | Nothing in sight, go the way with the longest open straight line |

Removing all map knowledge did not cost performance: with the longest corridor as R5, Version 5 wins more often than Version 4.2

## Version 5 - Fix view (Made before Version 5.1 changes)

New vision rule: Pac-Man only sees in the 4 directions, in a straight line up to the wall. He cannot see the side cells of junctions or corners, and cannot tell if a cell ahead is a junction or a corner. Changes from Version 4.2:

- **R4s**: removed, it used pellets on side cells. `pellet_side_d` and `towards_side_pellet_d` removed too
- **`corridor_ghost_d`**: scans the straight line up to the wall. No more stopping at the junction or looking past a corner. The power-pellet escape stays
- **`next_cell_unsafe_d`**: only the next cell and the one after it, on the same line. Only used by F1 now
- **`safe_d`**: not `blocked_d` and not `corridor_ghost_d`

Result: 199.61 ± 30.11, 0% wins (Version 4.2: 264.75 ± 16.39, 72%).

## Version 5.2

Merge of Version 5.1 (no map knowledge) and Version 5 - Fix view (new vision rule).

## Version 5.3

Without seeing side cells, two rules stopped helping, so they were removed (tested one at a time and stacked, seeds 1–500):

- **R2** (hunting): chasing frightened ghosts pulls Pac-Man away from the pellets. `frightened_approaching_d` removed too
- **R3s** (short side branch): turning into short branches no longer pays off

| Version | Seeds | Avg score | Std | Win rate |
|---|---|---|---|---|
| Version 5.2 | 100 | 241.73 | 35.08 | 5% |
| **Version 5.3** | 100 | **235.65** | **62.25** | **64%** |

## Version 5.4

Two changes on Version 5.3, tested one at a time and then together:

- **R4 sees pellets up to the wall**: `dot_d(10)` became `dot_d(100)`. Pac-Man already sees in a straight line up to the wall, so the 9-cell limit was only our choice. Seeing pellets at the far end of a line helps him find the last ones
- **corridor_ghost_d ignores a far ghost moving away**: cells are numbered from the one next to Pac-Man. A dangerous ghost on cells 1–3 always counts. On cell 4 or farther, if every dangerous ghost on that cell moves in direction `d` (away from Pac-Man), it is ignored and the scan goes on. Dangerous ghosts cannot reverse (only in a dead end), so a ghost moving away on the line cannot turn back towards Pac-Man. The power-pellet escape stays

### Production system

R4 and `corridor_ghost_d` changed. All other rules are the same as Version 5.3.

| Rule | Condition | Action | Description |
|---|---|---|---|
| R4 | `dot_d(100)` and `safe_d` | `d` | A pellet is visible in line, up to the wall, go towards it |

### Each change alone and combined (on Version 5.3)

| Variant | Seeds | Avg score | Std | Win rate |
|---|---|---|---|---|
| Version 5.3 | 100 | 235.65 | 62.25 | 64% |
| R4 up to the wall | 100 | 237.39 | 61.62 | 70% |
| **R4 up to the wall + far ghost moving away (kept)** | 100 | **235.94** | **65.99** | **74%** |

### Code cleanup (same results so it's still v5.4)

- **`blocked_d` → `wall_d`**: since Version 5.1, `blocked_d` only meant "the next cell is a wall", which is exactly the original `wall_up/left/down/right` perceptions. `blocked_d` was removed. F1 and F2 now use `wall_d`, and `safe_d` is not `wall_d` and not `corridor_ghost_d`
- **`dangerous_ghosts_at`**: returns the list of dangerous ghosts on a cell. `next_cell_unsafe_d` and `corridor_ghost_d` now share it, instead of each checking ghosts on their own

| Rule | Condition | Action | Description |
|---|---|---|---|
| F1 | not `wall_d` and not `next_cell_unsafe_d` | `d` | No safe direction, at least survive this step |
| F2 | not `wall_d` | `d` | Never stand still |


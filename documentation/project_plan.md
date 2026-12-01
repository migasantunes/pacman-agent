# Pac-Man Reactive Agent — Project Plan

## 1. Goal

Model and implement a **deterministic reactive agent** (a production system) that controls Pac-Man and gets the highest possible average score with one life. We have to deliver:

- **Code**: `agents.py` with `pacman_reactive_agent` implemented, plus any new perceptions in `pacman_perceptions.py`.
- **Report** (max. 10 pages): behaviour description, perceptions, actions, production system, development history (initial → intermediate → final models, each with its justification and average score), and a performance analysis based on at least 30 simulations (we will use 100).

**Internal target:** submit by **Monday 7 Dec, 22:00**, so we have a buffer day before the deadline.

## 2. How the work is split

The production system is an ordered rule list, and the first rule that matches decides the move. We split it into priority layers, and each person owns their layers from start to finish: the rules, the perceptions they need, their variants and benchmarks, and their section of the report.

| Priority | Layer | Owner | Responsibility |
|-------|--------|------|------------------------------------|
| 1 (highest) | **Survival** | Miguel | Avoid ghosts, escape when one is close, don't enter a corridor or dead end with an incoming ghost |
| 2 | **Hunting** | Francisco | Chase frightened ghosts; decide when to go for a power pellet |
| 3 | **Eating** | Francisco | Move towards visible pellets; break ties deterministically |
| 4 (default) | **Exploration** | Miguel | Movement when nothing is visible; prevent oscillation and loops |

**Shared work:** behaviour description, v0 baseline, benchmark harness (Miguel builds it, both use it), integration, performance analysis, final review.

**Variant testing:** each of us tests alternatives for our own rules (e.g. ghost range 3 vs 5) on the same 100 seeds and keeps the one that scores better. The variants we drop are documented as the intermediate models in the report.

**Defense rule:** both of us must be able to explain **every** rule and perception, not only our own. We review each other's layers before merging.

## 3. Schedule

| Day | Date | Miguel | Francisco | Together / milestone |
|---|-----|--------------|--------------|----------------|
| Tue | 1 Dec | Read the engine and perceptions | Read the engine and perceptions | Split agreed (done) |
| Wed | 2 Dec | Build the benchmark harness (`bench.py`) | Draft v0 rule list | **Session (~2 h):** behaviour description + v0 production system. **M0: v0 baseline score** |
| Thu | 3 Dec | Survival rules + perceptions | Eating rules + perceptions | Evening: merge + benchmark (**v1**) |
| Fri | 4 Dec | Survival variants; start exploration | Hunting rules (frightened ghosts, power pellets) | Evening: merge + benchmark (**v2**) |
| Sat | 5 Dec | Exploration + anti-oscillation | Hunting/eating variants | Evening: merge + benchmark (**v3**). **M1: feature freeze** |
| Sun | 6 Dec | Report: own sections + tuning | Report: own sections + tuning | Final 100-run benchmark of the frozen agent. **M2: final agent** |
| Mon | 7 Dec | Performance analysis + charts | Behaviour/intro sections, AI declaration | Cross-review (code + report), defense prep. **M3: submit by 22:00** |
| Tue | 8 Dec | — | — | Buffer only. **Official deadline** |

**After feature freeze (Sat evening), only bug fixes go into the agent.** Tuning numbers is allowed until Sunday's final benchmark.

## 4. Technical workflow

### 4.1 Git

- `main` always holds a working agent with a known benchmark score.
- Work branches: `survival`, `exploration` (Miguel); `hunting`, `eating` (Francisco).
- Variant branches: `survival/range3`, `eating/tiebreak-b`, etc.
- **Merge rule:** a branch goes into `main` only after a 100-seed benchmark that doesn't lower the mean score. The result goes in `results/log.md`.

### 4.2 Code structure (proposal)

Keep `pacman_reactive_agent` readable as a production system, so it maps one-to-one to the report:

```python
def pacman_reactive_agent(game_state):
    # Layer 1 - Survival
    if <condition>: return <action>(game_state)
    ...
    # Layer 2 - Hunting
    ...
    # Layer 3 - Eating
    ...
    # Layer 4 - Exploration (default)
    ...
```

- One `if` per production rule, with a comment giving its report ID (R1, R2, ...).
- New perceptions go in `pacman_perceptions.py`, each with a docstring saying why it exists (the report has to justify them).
- **No randomness and no hidden memory** in the agent. It must be deterministic and reactive. If anything relies on state (e.g. current direction), it must be read from `game_state`.

### 4.3 Benchmark harness (`bench.py`), owned by Miguel

- Sets `game_engine.FPS = 0` and `game_engine.VISUALISE = False` from the script, so `game_engine.py` stays untouched.
- Runs seeds 1–100 (`random.seed(i+1)`, same as `pacman.py`) with the official ghost policies.
- **Per-run timeout:** the engine loop has no step limit, so an oscillating agent would hang forever. Each run executes in a subprocess with a time limit and is logged as `timeout`.
- Writes a CSV `results/<version>.csv` with columns `seed, score, won, timed_out, duration_s`, and prints the mean, standard deviation, win rate and timeouts.
- `python bench.py <version-name>` is the only command needed.

### 4.4 Known pitfalls

1. **Frightened mode lasts 10 real seconds**, not a fixed number of steps. Headless runs fit far more steps into those 10 seconds than visual runs, and results also depend on how fast the machine is. **All official benchmarks run headless on the same machine (Miguel's).** We mention this in the report.
2. **Oscillation / infinite games:** treat any timeout as a bug for the exploration layer.
3. **The provided perceptions only look in straight lines** (blocked by walls, true/false only). We add our own only where needed, and justify each one.
4. **Determinism:** ties between equal options must always be broken in a fixed order (e.g. up > left > down > right).

## 5. Report plan (max. 10 pages)

| # | Section | Owner | ~Pages |
|--|------------------------------|---------|---|
| 1 | Introduction and approach | Francisco | 0.5 |
| 2 | Behaviour in natural language | Together | 1 |
| 3 | Perceptions (provided + new, with justification) | Each for own layers | 1.5 |
| 4 | Actions | Francisco | 0.25 |
| 5 | Final production system (rule table R1…Rn) | Each for own layers | 2 |
| 6 | Development process: v0 → final, models + scores per version | Each for own variants | 2.5 |
| 7 | Performance analysis (100 runs: mean, std, win rate, score distribution, comparison across versions) | Miguel | 1.5 |
| 8 | Conclusions and limitations | Together | 0.5 |
| — | AI usage declaration (required by the brief) | Together | 0.25 |

Every version in section 6 needs: **a model description + justification + average score (± std)**. The data comes straight from `results/`.

## 6. Deliverables checklist

- [ ] `pacman_reactive_agent` implemented, deterministic, no `random` calls
- [ ] New perceptions in `pacman_perceptions.py`, each documented
- [ ] `pacman.py` with the Test section commented out and the TP1 section active
- [ ] `game_engine.py` unchanged apart from the FPS/VISUALISE toggle the brief allows
- [ ] Final benchmark: 100 runs, CSV saved
- [ ] Report ≤ 10 pages, all sections above, AI use declared
- [ ] Both members reviewed all of the code and the report (defense-ready)
- [ ] Submitted on InforEstudante by 7 Dec, 22:00

## 7. Risks

| Risk | Mitigation |
|--------------|----------------|
| Layers conflict when merged (e.g. eating pulls Pac-Man into a ghost) | Survival always has top priority; merge and benchmark every evening, not only at the end |
| Benchmarks not comparable | Same seeds, headless, same machine, versions logged in `results/log.md` |
| Runs hang | Per-run timeout in `bench.py` |
| Running out of time for the report | Feature freeze Sat evening; report sections drafted alongside the code |
| One member can't explain the other's rules at the defense | Mandatory cross-review before each merge and on Monday |

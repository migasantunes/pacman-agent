import csv
import os
import subprocess
import sys

import numpy as np
import random

import game_engine
import agents

game_engine.FPS = 0
game_engine.VISUALISE = False

N_RUNS = 100
RESULTS_DIR = "results"
SUMMARY_FILE = os.path.join(RESULTS_DIR, "benchmarks.csv")
REPO_URL = "https://github.com/migasantunes/pacman-agent/commit/"

def git_commit():
    """Return the HEAD commit hash. Abort if tracked files have uncommitted changes,
    because then the hash would not describe the code being benchmarked."""
    dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"],
                           capture_output=True, text=True).stdout.strip()
    if dirty:
        sys.exit("Uncommitted changes in tracked files, commit before benchmarking:\n" + dirty)
    return subprocess.run(["git", "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()

def run_one(seed):
    """Play one game with the given seed. Returns (score, won)."""
    last = {}

    def policy(game_state): # This is to capture the game state, in order to have win/lose
        last['state'] = game_state
        agents.pacman_reactive_agent(game_state)

    random.seed(seed)
    ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent]
    frightened_ghost_policies = [agents.run_away_from_pacman for _ in range(4)]
    score = game_engine.main(policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
    return score, int(last['state']['won'])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Use: python bench.py <version-name>")
    version = sys.argv[1]
    runs_file = os.path.join(RESULTS_DIR, version + ".csv")

    # Checks
    if os.path.exists(runs_file):
        sys.exit(f"{runs_file} already exists, pick another version name.")
    commit = git_commit()
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Run the games
    rows = []
    for i in range(N_RUNS):
        score, won = run_one(i + 1)
        rows.append((i + 1, score, won))

    scores = np.array([r[1] for r in rows])
    wins = np.array([r[2] for r in rows])
    win_rate = wins.mean()
    avg, std = scores.mean(), scores.std()

    # Per-version file
    with open(runs_file, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seed", "score", "won"])
        w.writerows(rows)

    # Summary file
    new_summary = not os.path.exists(SUMMARY_FILE)
    if not new_summary:
        # Drop empty rows (e.g. left by a spreadsheet editor) so the new row goes right after the last result
        with open(SUMMARY_FILE, newline="") as f:
            lines = [l for l in f.read().splitlines() if l.strip(", \t")]
        with open(SUMMARY_FILE, "w", newline="") as f:
            f.write("\n".join(lines) + "\n")
    with open(SUMMARY_FILE, "a", newline="") as f:
        w = csv.writer(f)
        if new_summary:
            w.writerow(["version", "win_rate", "avg_score", "std", "commit"])
        w.writerow([version, round(win_rate, 3), round(avg, 2), round(std, 2), REPO_URL + commit])

    print(f"{version}: avg {avg:.2f} ± {std:.2f} | win rate {win_rate:.1%} | commit {commit[:7]}")
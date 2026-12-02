import sys

import game_engine
import agents
import numpy as np
import random

game_engine.FPS = 0
game_engine.VISUALISE = False

# ALWAYS CHANGE THE NAME OF THE VERSION WHENEVER BENCHMARKING
VERSION = sys.argv[1] if len(sys.argv) > 1 else "random"

if __name__ == "__main__":
    scores = np.zeros(100)
    for i in range(100):
        random.seed(i+1)
        pacman_policy = agents.pacman_reactive_agent    
        ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent] 
        frightened_ghost_policies = [agents.run_away_from_pacman for _ in range(4)]
        scores[i] = game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic.txt')
    
    np.save("results/benchmark_" + VERSION + ".npy", scores)
    print("Average score: ", np.mean(scores), "Standard deviation: ", np.std(scores))
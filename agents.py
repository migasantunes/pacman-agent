import game_engine
import pygame
import pacman_perceptions
import random
import numpy as np

def keyboard_controller(game_state):
    direction = None
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_state['running'] = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = 'up'
            elif event.key == pygame.K_DOWN:
                direction = 'down'
            elif event.key == pygame.K_LEFT:
                direction = 'left'
            elif event.key == pygame.K_RIGHT:
                direction = 'right'
                
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    
    if (direction is None and not game_engine.PACMAN_CONTINUOUS_MOTION) or direction in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']
        pacman['direction'] = direction
            
    elif direction is not None and direction not in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        #pacman['previous_direction'] = pacman['direction']
        pacman['next_direction'] = direction
        
    elif direction is None and game_engine.PACMAN_CONTINUOUS_MOTION and pacman['next_direction'] in game_engine.get_valid_directions((pacman['x'],pacman['y']), grid, grid_size):
        pacman['previous_direction'] = pacman['direction']

        pacman['direction'] = pacman['next_direction']
        pacman['next_direction'] = None
        
def random_walk(agent, game_state):
    grid = game_state['grid']
    grid_size = game_state['grid_size']
    directions = game_engine.get_valid_directions((agent['x'],agent['y']), grid, grid_size)
    if len(directions)>1 and agent['direction'] is not None and game_engine.opposite_direction(agent['direction']) in directions:
        directions.remove(game_engine.opposite_direction(agent['direction']))

    agent['direction'] = random.choice(directions)
    

def stationary_agent(ghost, game_state):
    pass
    
#ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state,'up')
    
def down(game_state):
    game_engine.set_pacman_direction(game_state,'down')
    
def left(game_state):
    game_engine.set_pacman_direction(game_state,'left')
    
def right(game_state):
    game_engine.set_pacman_direction(game_state,'right')
  
##---TP1---

# Memory: one coordinate, pacman['pellet_memory'] = last pellet seen but not taken (None if empty)

def forget_eaten_pellet(game_state):
    # Memory update: Pac-Man is on the remembered pellet, so it has been eaten
    pacman = game_state['pacman']
    if pacman.get('pellet_memory') == (pacman['x'], pacman['y']):
        pacman['pellet_memory'] = None

def remember_skipped_pellet(game_state):
    # Memory update: store the first pellet visible in a direction Pac-Man did not take
    pacman = game_state['pacman']
    for d in ['up', 'left', 'down', 'right']:
        if d != pacman['direction']:
            cell = pacman_perceptions.visible_pellet(game_state, d)
            if cell is not None:
                pacman['pellet_memory'] = cell
                return

def act_and_remember(action, game_state):
    # Execute the action, then store a pellet seen in a direction not taken
    action(game_state)
    remember_skipped_pellet(game_state)

# Pac-Man reactive agent

def pacman_reactive_agent(game_state):
    P = pacman_perceptions
    forget_eaten_pellet(game_state)

    # Layer 1 - Survival
    # R1 - danger ahead -> first safe direction
    if P.danger_ahead(game_state) and P.safe(game_state, 'up'):    return act_and_remember(up, game_state)
    if P.danger_ahead(game_state) and P.safe(game_state, 'left'):  return act_and_remember(left, game_state)
    if P.danger_ahead(game_state) and P.safe(game_state, 'down'):  return act_and_remember(down, game_state)
    if P.danger_ahead(game_state) and P.safe(game_state, 'right'): return act_and_remember(right, game_state)

    # Layer 2 - Hunting
    # R2 - frightened ghost coming towards Pac-Man, in line or from a side cell of the line -> go towards it
    if (P.frightened_approaching(game_state, 'up') or P.frightened_side(game_state, 'up')) and P.safe(game_state, 'up'):             return act_and_remember(up, game_state)
    if (P.frightened_approaching(game_state, 'left') or P.frightened_side(game_state, 'left')) and P.safe(game_state, 'left'):       return act_and_remember(left, game_state)
    if (P.frightened_approaching(game_state, 'down') or P.frightened_side(game_state, 'down')) and P.safe(game_state, 'down'):       return act_and_remember(down, game_state)
    if (P.frightened_approaching(game_state, 'right') or P.frightened_side(game_state, 'right')) and P.safe(game_state, 'right'):    return act_and_remember(right, game_state)

    # Layer 3 - Eating
    # R3s - pellet in the next cell of a short side branch -> clean it now (FOR K<=2)
    if P.dot_up(game_state, range=2) and not P.moving_up(game_state) and P.open_length(game_state, 'up') <= 2 and P.safe(game_state, 'up'):             return act_and_remember(up, game_state)
    if P.dot_left(game_state, range=2) and not P.moving_left(game_state) and P.open_length(game_state, 'left') <= 2 and P.safe(game_state, 'left'):     return act_and_remember(left, game_state)
    if P.dot_down(game_state, range=2) and not P.moving_down(game_state) and P.open_length(game_state, 'down') <= 2 and P.safe(game_state, 'down'):     return act_and_remember(down, game_state)
    if P.dot_right(game_state, range=2) and not P.moving_right(game_state) and P.open_length(game_state, 'right') <= 2 and P.safe(game_state, 'right'): return act_and_remember(right, game_state)

    # R3a - pellet in the next cell, in the direction already moving -> keep going
    if P.dot_up(game_state, range=2) and P.moving_up(game_state) and P.safe(game_state, 'up'):          return act_and_remember(up, game_state)
    if P.dot_left(game_state, range=2) and P.moving_left(game_state) and P.safe(game_state, 'left'):    return act_and_remember(left, game_state)
    if P.dot_down(game_state, range=2) and P.moving_down(game_state) and P.safe(game_state, 'down'):    return act_and_remember(down, game_state)
    if P.dot_right(game_state, range=2) and P.moving_right(game_state) and P.safe(game_state, 'right'): return act_and_remember(right, game_state)

    # R3 - pellet in the next cell
    if P.dot_up(game_state, range=2) and P.safe(game_state, 'up'):       return act_and_remember(up, game_state)
    if P.dot_left(game_state, range=2) and P.safe(game_state, 'left'):   return act_and_remember(left, game_state)
    if P.dot_down(game_state, range=2) and P.safe(game_state, 'down'):   return act_and_remember(down, game_state)
    if P.dot_right(game_state, range=2) and P.safe(game_state, 'right'): return act_and_remember(right, game_state)

    # R4 - pellet visible in line
    if P.dot_up(game_state, range=10) and P.safe(game_state, 'up'):       return act_and_remember(up, game_state)
    if P.dot_left(game_state, range=10) and P.safe(game_state, 'left'):   return act_and_remember(left, game_state)
    if P.dot_down(game_state, range=10) and P.safe(game_state, 'down'):   return act_and_remember(down, game_state)
    if P.dot_right(game_state, range=10) and P.safe(game_state, 'right'): return act_and_remember(right, game_state)

    
    # Layer 4 - Exploration
    # R5m - a pellet is in memory -> wandering direction that gets closest to it
    if P.towards_memory(game_state, 'up'):    return up(game_state)
    if P.towards_memory(game_state, 'left'):  return left(game_state)
    if P.towards_memory(game_state, 'down'):  return down(game_state)
    if P.towards_memory(game_state, 'right'): return right(game_state)

    # R5 - wandering direction with the longest open straight line (ties: towards the centre, vertical first)
    if P.longest_corridor(game_state, 'up'):    return up(game_state)
    if P.longest_corridor(game_state, 'left'):  return left(game_state)
    if P.longest_corridor(game_state, 'down'):  return down(game_state)
    if P.longest_corridor(game_state, 'right'): return right(game_state)

    # Last resort - no safe direction at all
    # Fallback 1 - at least survive this step
    if not P.blocked(game_state, 'up') and not P.next_cell_unsafe(game_state, 'up'):       return up(game_state)
    if not P.blocked(game_state, 'left') and not P.next_cell_unsafe(game_state, 'left'):   return left(game_state)
    if not P.blocked(game_state, 'down') and not P.next_cell_unsafe(game_state, 'down'):   return down(game_state)
    if not P.blocked(game_state, 'right') and not P.next_cell_unsafe(game_state, 'right'): return right(game_state)

    # Fallback 2 - never stand still
    if not P.blocked(game_state, 'up'):    return up(game_state)
    if not P.blocked(game_state, 'left'):  return left(game_state)
    if not P.blocked(game_state, 'down'):  return down(game_state)
    if not P.blocked(game_state, 'right'): return right(game_state)
    
def blinky_agent(ghost, game_state):
    #moves towards pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    
def pinky_agent(ghost, game_state):
    #moves to 4 cells in front of pacman
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']

    target_pos = game_engine.compute_new_pos((pacman['x'],pacman['y']), pacman['direction'], 4)

    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
    
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, target_pos)
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, target_pos)
        
        if cand_dist < best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir

    
def inky_agent(ghost, game_state):
    random_walk(ghost, game_state)
    
def clyde_agent(ghost, game_state):
    #moves towards pacman if far, otherwise moves randomly
    pacman = game_state['pacman']
    dist = game_engine.manhattan_distance((ghost['x'],ghost['y']), (pacman['x'],pacman['y']))
    if dist > 5:
        blinky_agent(ghost, game_state)
    else:
        random_walk(ghost, game_state)
    


def run_away_from_pacman(ghost, game_state):
    pacman = game_state['pacman']
    grid = game_state['grid']
    grid_size = game_state['grid_size']


    directions = game_engine.get_valid_directions((ghost['x'],ghost['y']), grid, grid_size)    
    op = game_engine.opposite_direction(ghost['direction'])
    if len(directions)>1 and op in directions:    
        directions.remove(op)
        
    curr_pos = (ghost['x'],ghost['y'])
    best_pos = game_engine.compute_new_pos(curr_pos, directions[0])
    best_dist = game_engine.manhattan_distance(best_pos, (pacman['x'],pacman['y']))
    best_dir = directions[0]
    
    for dir in directions:
        cand_pos = game_engine.compute_new_pos(curr_pos, dir)
        cand_dist = game_engine.manhattan_distance(cand_pos, (pacman['x'],pacman['y']))
        
        if cand_dist > best_dist:
            best_dist = cand_dist
            best_pos = cand_pos
            best_dir = dir
    ghost['direction'] = best_dir
    
    


def get_neighbours(s, valid_positions):
    valid_neighbours = []
    xs, ys = valid_positions[s]
    for x in (xs-1, xs, xs+1):
        for y in (ys-1, ys, ys+1):
            if (x, y) in valid_positions:
                valid_neighbours.append(valid_positions.index((x,y)))
    return valid_neighbours
            

    
    

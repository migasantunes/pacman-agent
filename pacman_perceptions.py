import game_engine

def ghost_up(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
                    
            visibility += 1
    return False

def ghost_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False

def dot_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
def dot_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def dot_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
def dot_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def ghost_frightened_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] - visibility and ghost['x'] == pacman['x']:
                    return True
            visibility += 1
    return False

def ghost_frightened_down(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y'] + visibility and ghost['x'] == pacman['x']:
                    return True

            visibility += 1
    return False

def ghost_frightened_left(game_state, range=1):
    pacman = game_state['pacman']
    
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x']- visibility:
                    return True
            visibility += 1
    return False

def ghost_frightened_right(game_state, range=1):
    pacman = game_state['pacman']
        
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            for ghost in game_state['ghosts']:
                if ghost['alive'] and ghost['scared'] and ghost['y'] == pacman['y']  and ghost['x'] == pacman['x'] + visibility:
                    return True
            visibility += 1
    return False

def wall_up(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == 0 or game_state['grid'][pacman['y'] - 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_down(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == game_state['grid_size'][1]-1 or game_state['grid'][pacman['y'] + 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_left(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == 0 or game_state['grid'][pacman['y']][pacman['x'] - 1] == game_engine.WALL:
        return True
    return False

def wall_right(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == game_state['grid_size'][0]-1 or game_state['grid'][pacman['y']][pacman['x'] + 1] == game_engine.WALL:
        return True
    return False

# In other words, these perceptions check where Pac-Man is facing
def moving_up(game_state):
    return game_state['pacman']['direction'] == 'up'

def moving_down(game_state):
    return game_state['pacman']['direction'] == 'down'

def moving_left(game_state):
    return game_state['pacman']['direction'] == 'left'

def moving_right(game_state):
    return game_state['pacman']['direction'] == 'right'

# Survival perceptions

def dangerous_ghost_at(game_state, pos):
    # True if an alive, non-frightened ghost is on this cell
    for ghost in game_state['ghosts']:
        if ghost['alive'] and not ghost['scared'] and (ghost['x'], ghost['y']) == pos:
            return True
    return False

def blocked(game_state, d):
    # True if Pac-Man cannot (wall) or must not (ghost house) move in direction d
    pacman = game_state['pacman']
    pos = (pacman['x'], pacman['y'])
    if d not in game_engine.get_valid_directions(pos, game_state['grid'], game_state['grid_size']):
        return True
    return (pos, d) in {((13, 11), 'down'), ((14, 11), 'down')} # These are the ghost house entrance

def next_cell_unsafe(game_state, d):
    # True if a dangerous ghost is on the next cell in direction d or on any cell adjacent to it.
    pacman = game_state['pacman']
    nxt = game_engine.compute_new_pos((pacman['x'], pacman['y']), d)
    if dangerous_ghost_at(game_state, nxt):
        return True
    for n in game_engine.get_valid_directions(nxt, game_state['grid'], game_state['grid_size']):
        if dangerous_ghost_at(game_state, game_engine.compute_new_pos(nxt, n)):
            return True
    return False

def ghost_steps_to(game_state, target, max_steps=40):
    # Fewest steps any dangerous ghost needs to reach target, moving like ghosts do
    grid, grid_size = game_state['grid'], game_state['grid_size']
    best = max_steps
    for ghost in game_state['ghosts']:
        if not ghost['alive'] or ghost['scared']:
            continue
        start = (ghost['x'], ghost['y'])
        if start == target:
            return 0
        frontier = [(start, ghost['direction'])]
        seen = set(frontier)
        for steps in range(1, best):
            next_frontier = []
            reached = False
            for pos, came in frontier:
                dirs = game_engine.get_valid_directions(pos, grid, grid_size)
                back = game_engine.opposite_direction(came)
                if len(dirs) > 1 and back in dirs:
                    dirs.remove(back)
                for n in dirs:
                    new_pos = game_engine.compute_new_pos(pos, n)
                    if new_pos == target:
                        reached = True
                    if (new_pos, n) not in seen:
                        seen.add((new_pos, n))
                        next_frontier.append((new_pos, n))
            if reached:
                best = steps
                break
            frontier = next_frontier
    return best

def corridor_ghost(game_state, d, max_steps=30):
    # True if the corridor in direction d is a trap: a dangerous ghost is inside it
    # or a dangerous ghost can reach the junction at its end no later than Pac-Man
    grid, grid_size = game_state['grid'], game_state['grid_size']
    pacman = game_state['pacman']
    pos, came = (pacman['x'], pacman['y']), d
    for steps in range(1, max_steps + 1):
        pos = game_engine.compute_new_pos(pos, came)
        if dangerous_ghost_at(game_state, pos):
            return True
        exits = game_engine.get_valid_directions(pos, grid, grid_size)
        if len(exits) >= 3:  # junction reached after `steps` moves
            return ghost_steps_to(game_state, pos) <= steps
        forward = [e for e in exits if e != game_engine.opposite_direction(came)]
        if not forward:  # dead end
            return False
        came = forward[0]
    return False

def safe(game_state, d):
    # The next cell can't be reached by a ghost this tick and its corridor has no dangerous ghost.
    return (not blocked(game_state, d)
            and not next_cell_unsafe(game_state, d)
            and not corridor_ghost(game_state, d))

def danger_ahead(game_state):
    # Pac-Man's current direction is open but not safe.
    cur = game_state['pacman']['direction']
    return not blocked(game_state, cur) and not safe(game_state, cur)
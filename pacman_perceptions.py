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

def ghost_not_moving_away(game_state, pos, away_dir):
    # True if a dangerous ghost is on pos and is not moving in away_dir (ghost can't reverse)
    for ghost in game_state['ghosts']:
        if (ghost['alive'] and not ghost['scared']
                and (ghost['x'], ghost['y']) == pos and ghost['direction'] != away_dir):
            return True
    return False

def corridor_ghost(game_state, d, max_steps=30):
    # True if the corridor in direction d is dangerous
    # If a power pellet is reached before any ghost is seen, the corridor is an escape
    grid, grid_size = game_state['grid'], game_state['grid_size']
    pacman = game_state['pacman']
    pos, came = (pacman['x'], pacman['y']), d
    for _ in range(max_steps):
        pos = game_engine.compute_new_pos(pos, came)
        if dangerous_ghost_at(game_state, pos):
            return True
        if grid[pos[1]][pos[0]] == game_engine.POWER_PELLET:  # power pellet first = escape
            return False
        exits = game_engine.get_valid_directions(pos, grid, grid_size)
        if len(exits) >= 3:  # junction reached
            for n in exits:
                if n != game_engine.opposite_direction(came):
                    if ghost_not_moving_away(game_state, game_engine.compute_new_pos(pos, n), n):
                        return True
            # straight line past the junction, same direction
            line = pos
            while True:
                line = game_engine.compute_new_pos(line, came)
                if not game_engine.valid_position(line[0], line[1], grid):
                    break
                if ghost_not_moving_away(game_state, line, came):
                    return True
            return False
        forward = [e for e in exits if e != game_engine.opposite_direction(came)]
        if not forward:  # dead end
            return False
        if forward[0] != came:  # corner: only the first cell around it is visible
            return dangerous_ghost_at(game_state, game_engine.compute_new_pos(pos, forward[0]))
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

# Hunting perceptions

def frightened_approaching(game_state, d, dist=6):
    pacman = game_state['pacman']
    towards_pacman = game_engine.opposite_direction(d)
    for v in range(1, dist):
        x, y = game_engine.compute_new_pos((pacman['x'], pacman['y']), d, v)
        if not game_engine.valid_position(x, y, game_state['grid']):
            return False
        for ghost in game_state['ghosts']:
            if ghost['alive'] and ghost['scared'] and (ghost['x'], ghost['y']) == (x, y):
                return ghost['direction'] == towards_pacman
    return False

def frightened_side(game_state, d, max_k=3):
    # True if a frightened ghost is on the first cell of a side opening, at most max_k cells
    # away along the line, and is moving into the line. Frightened ghosts can't reverse.
    grid, grid_size = game_state['grid'], game_state['grid_size']
    pacman = game_state['pacman']
    pos = (pacman['x'], pacman['y'])
    for _ in range(max_k):
        pos = game_engine.compute_new_pos(pos, d)
        if not game_engine.valid_position(pos[0], pos[1], grid):
            return False
        for side in game_engine.get_valid_directions(pos, grid, grid_size):
            if side in (d, game_engine.opposite_direction(d)):
                continue
            cell = game_engine.compute_new_pos(pos, side)
            for ghost in game_state['ghosts']:
                if (ghost['alive'] and ghost['scared'] and (ghost['x'], ghost['y']) == cell
                        and ghost['direction'] == game_engine.opposite_direction(side)):
                    return True
    return False

# Exploration perceptions

def visible_pellet(game_state, d, max_range=10):
    # Position of the nearest pellet seen in a straight line in direction d, or None.
    pacman = game_state['pacman']
    pos = (pacman['x'], pacman['y'])
    for k in range(1, max_range):
        cell = game_engine.compute_new_pos(pos, d, k)
        if not game_engine.valid_position(cell[0], cell[1], game_state['grid']):
            return None
        if game_state['grid'][cell[1]][cell[0]] in (game_engine.DOT, game_engine.POWER_PELLET):
            return cell
    return None

def open_length(game_state, d):
    # Number of open cells in a straight line in direction d before the next wall
    pacman = game_state['pacman']
    pos = (pacman['x'], pacman['y'])
    k = 0
    while True:
        cell = game_engine.compute_new_pos(pos, d, k + 1)
        if not game_engine.valid_position(cell[0], cell[1], game_state['grid']):
            return k
        k += 1

def centre_order(game_state):
    # Tie-break order while wandering: towards the centre of the map first, vertical axis first.
    # Example: Pac-Man in the bottom-left quarter -> up, right, left, down
    pacman = game_state['pacman']
    width, height = game_state['grid_size']
    vertical = 'up' if pacman['y'] > (height - 1) / 2 else 'down'
    horizontal = 'left' if pacman['x'] > (width - 1) / 2 else 'right'
    return [vertical, horizontal,
            game_engine.opposite_direction(horizontal),
            game_engine.opposite_direction(vertical)]

def can_wander(game_state, d):
    # d is safe and is not a reversal of the current direction
    return safe(game_state, d) and game_state['pacman']['direction'] != game_engine.opposite_direction(d)

def towards_memory(game_state, d):
    # d is the wandering direction whose next cell is closest to the remembered pellet.
    # Ties broken by centre_order.
    target = game_state['pacman'].get('pellet_memory') # The pellet in memory, or None
    if target is None:
        return False
    pacman = game_state['pacman']
    pos = (pacman['x'], pacman['y'])
    order = centre_order(game_state)
    options = [o for o in order if can_wander(game_state, o)]
    if not options:
        return False
    best = min(options, key=lambda o: (game_engine.manhattan_distance(game_engine.compute_new_pos(pos, o), target),
                                       order.index(o)))
    return best == d

def longest_corridor(game_state, d):
    # d is the wandering direction with the longest open straight line. Ties broken by centre_order.
    order = centre_order(game_state)
    options = [o for o in order if can_wander(game_state, o)]
    if not options:
        return False
    best = min(options, key=lambda o: (-open_length(game_state, o), order.index(o)))
    return best == d

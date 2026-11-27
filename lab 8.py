"""
Lab 8 - Informed Search
"""
import heapq

# ======================================================================
#  ROMANIA MAP
# ======================================================================

# Step 1: The map. Each city has its neighbours and the road cost (distance).
graph = {
    "Arad":           {"Zerind": 75, "Sibiu": 140, "Timisoara": 118},
    "Zerind":         {"Arad": 75, "Oradea": 71},
    "Oradea":         {"Zerind": 71, "Sibiu": 151},
    "Sibiu":          {"Arad": 140, "Oradea": 151, "Fagaras": 99, "Rimnicu Vilcea": 80},
    "Timisoara":      {"Arad": 118, "Lugoj": 111},
    "Lugoj":          {"Timisoara": 111, "Mehadia": 70},
    "Mehadia":        {"Lugoj": 70, "Dobreta": 75},
    "Dobreta":        {"Mehadia": 75, "Craiova": 120},
    "Craiova":        {"Dobreta": 120, "Rimnicu Vilcea": 146, "Pitesti": 138},
    "Rimnicu Vilcea": {"Sibiu": 80, "Craiova": 146, "Pitesti": 97},
    "Fagaras":        {"Sibiu": 99, "Bucharest": 211},
    "Pitesti":        {"Rimnicu Vilcea": 97, "Craiova": 138, "Bucharest": 101},
    "Bucharest":      {"Fagaras": 211, "Pitesti": 101, "Giurgiu": 90, "Urziceni": 85},
    "Giurgiu":        {"Bucharest": 90},
    "Urziceni":       {"Bucharest": 85, "Hirsova": 98, "Vaslui": 142},
    "Hirsova":        {"Urziceni": 98, "Eforie": 86},
    "Eforie":         {"Hirsova": 86},
    "Vaslui":         {"Urziceni": 142, "Iasi": 92},
    "Iasi":           {"Vaslui": 92, "Neamt": 87},
    "Neamt":          {"Iasi": 87},
}

# Step 2: Heuristic h(n) = straight-line distance to Bucharest (from the table).
h_romania = {
    "Arad": 366, "Bucharest": 0, "Craiova": 160, "Dobreta": 242, "Eforie": 161,
    "Fagaras": 176, "Giurgiu": 77, "Hirsova": 151, "Iasi": 226, "Lugoj": 244,
    "Mehadia": 241, "Neamt": 234, "Oradea": 380, "Pitesti": 100,
    "Rimnicu Vilcea": 193, "Sibiu": 253, "Timisoara": 329, "Urziceni": 80,
    "Vaslui": 199, "Zerind": 374,
}


def build_path(parent, goal):
    """Walk back from the goal to the start using the parent links."""
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]

# ----------------------------------------------------------------------
# TASK 1: GREEDY BEST FIRST SEARCH   f(n) = h(n)
# ----------------------------------------------------------------------
def greedy_best_first(graph, h, start, goal):
    # Step 1: OPEN list = priority queue ordered by h(n) only.
    open_list = [(h[start], start)]
    parent = {start: None}          # remembers who came before each city
    closed = set()                  # CLOSED list = already expanded cities

    # Step 2: Repeat while there are cities waiting in OPEN.
    while open_list:
        # Step 3: Take the city with the smallest h(n).
        _, current = heapq.heappop(open_list)

        # Step 4: Goal check.
        if current == goal:
            path = build_path(parent, goal)
            cost = sum(graph[path[i]][path[i + 1]] for i in range(len(path) - 1))
            return path, cost

        if current in closed:
            continue
        closed.add(current)         # Step 5: move current to CLOSED

        # Step 6: Look at all neighbours.
        for neighbour in graph[current]:
            if neighbour not in closed and neighbour not in parent:
                parent[neighbour] = current
                heapq.heappush(open_list, (h[neighbour], neighbour))

    return None, None               # OPEN became empty -> no solution


# ----------------------------------------------------------------------
# TASK 2: A* SEARCH   f(n) = g(n) + h(n)
# ----------------------------------------------------------------------
def a_star(graph, h, start, goal):
    # Step 1: OPEN list ordered by f(n) = g(n) + h(n). Start has g = 0.
    open_list = [(h[start], start)]
    g = {start: 0}                  # g(n) = real cost from start to n
    parent = {start: None}
    closed = set()

    # Step 2: Repeat while OPEN is not empty.
    while open_list:
        # Step 3: Take the node with the lowest f(n).
        f, current = heapq.heappop(open_list)

        if current in closed:       # skip old, worse entries
            continue

        # Step 4: Goal check.
        if current == goal:
            return build_path(parent, goal), g[goal]

        closed.add(current)         # Step 5: move current to CLOSED

        # Step 6: Check every neighbour.
        for neighbour, step_cost in graph[current].items():
            new_g = g[current] + step_cost          # successor_current_cost

            # Step 7: Only keep the neighbour if we found a cheaper way to it.
            if neighbour not in g or new_g < g[neighbour]:
                g[neighbour] = new_g
                parent[neighbour] = current
                heapq.heappush(open_list, (new_g + h[neighbour], neighbour))
                closed.discard(neighbour)           # re-open if it was closed

    return None, None


# ======================================================================
# PART 3 : 8-PUZZLE USING A*
# ======================================================================

# State = tuple of 9 numbers read row by row. 0 means the empty square.
INITIAL = (1, 2, 3,
           5, 6, 0,
           7, 8, 4)

GOAL = (1, 2, 3,
        5, 8, 6,
        0, 7, 4)


def misplaced_tiles(state, goal):
    """Heuristic 1: count tiles (not the blank) that are in the wrong place."""
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])


def manhattan(state, goal):
    """Heuristic 2 (own heuristic): total distance of every tile from its goal square."""
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            j = goal.index(tile)
            total += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return total


def get_neighbours(state):
    """All states reachable by sliding one tile into the blank."""
    result = []
    b = state.index(0)                      # position of blank
    row, col = divmod(b, 3)
    moves = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
    for name, (dr, dc) in moves.items():
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            n = r * 3 + c
            new = list(state)
            new[b], new[n] = new[n], new[b]  # slide the tile
            result.append((name, tuple(new)))
    return result


def is_solvable(state, goal):
    """An 8-puzzle can be solved only if both states have the same inversion parity."""
    def inversions(s):
        t = [x for x in s if x != 0]
        return sum(1 for i in range(len(t)) for j in range(i + 1, len(t)) if t[i] > t[j])
    return inversions(state) % 2 == inversions(goal) % 2


def solve_puzzle(start, goal, heuristic=misplaced_tiles):
    # Step 1: Check the puzzle can be solved at all.
    if not is_solvable(start, goal):
        return None

    # Step 2: OPEN list. Each item = (f, counter, state). The counter avoids ties.
    counter = 0
    open_list = [(heuristic(start, goal), counter, start)]
    g = {start: 0}                          # g(n) = number of moves so far
    parent = {start: (None, None)}          # state -> (previous state, move name)
    closed = set()
    expanded = 0

    # Step 3: Main loop.
    while open_list:
        f, _, current = heapq.heappop(open_list)

        if current in closed:
            continue

        # Step 4: Goal check -> rebuild the moves.
        if current == goal:
            steps = []
            s = current
            while parent[s][0] is not None:
                prev, move = parent[s]
                steps.append((move, s))
                s = prev
            steps.reverse()
            return steps, expanded

        closed.add(current)
        expanded += 1

        # Step 5: Try every possible move. Each move costs 1.
        for move, nxt in get_neighbours(current):
            new_g = g[current] + 1
            if nxt not in g or new_g < g[nxt]:
                g[nxt] = new_g
                parent[nxt] = (current, move)
                counter += 1
                heapq.heappush(open_list, (new_g + heuristic(nxt, goal), counter, nxt))
                closed.discard(nxt)

    return None


def print_board(state):
    for r in range(3):
        print(" ".join(str(x) if x != 0 else "_" for x in state[r * 3:r * 3 + 3]))


# ======================================================================
# MAIN : run all three tasks
# ======================================================================
if __name__ == "__main__":
    start, goal = "Arad", "Bucharest"

    print("=" * 50)
    print("TASK 1: Greedy Best First Search")
    print("=" * 50)
    path, cost = greedy_best_first(graph, h_romania, start, goal)
    print("Path :", " -> ".join(path))
    print("Cost :", cost)

    print("\n" + "=" * 50)
    print("TASK 2: A* Search")
    print("=" * 50)
    path, cost = a_star(graph, h_romania, start, goal)
    print("Path :", " -> ".join(path))
    print("Cost :", cost)

    print("\n" + "=" * 50)
    print("TASK 3: 8-Puzzle using A*")
    print("=" * 50)
    for name, hfunc in [("Misplaced Tiles", misplaced_tiles), ("Manhattan Distance", manhattan)]:
        result = solve_puzzle(INITIAL, GOAL, hfunc)
        print(f"\nHeuristic: {name}")
        if result is None:
            print("No solution.")
            continue
        steps, expanded = result
        print("Start:")
        print_board(INITIAL)
        for i, (move, state) in enumerate(steps, 1):
            print(f"\nMove {i}: blank goes {move}")
            print_board(state)
        print(f"\nTotal moves: {len(steps)} | Nodes expanded: {expanded}")
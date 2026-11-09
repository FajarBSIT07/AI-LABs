#Task 1
# Depth Limited Search (DLS)
print("------------------------------Task 1------------------------------------------")
# Creating the tree 
graph = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'K': ['N', 'M'],
    'F': [],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'I': ['L'],
    'J': [],
    'N': [],
    'M': [],
    'G': [],
    'C': [],
    'H': [],
    'L': []
}

# Depth Limited Search function
def DLS(node, goal, limit, path):

    # Add current node to path
    path.append(node)

    # Check if goal is found
    if node == goal:
        return True

    # Stop searching if depth limit is reached
    if limit <= 0:
        path.pop()
        return False

    # Visit all children one by one
    for child in graph[node]:

        if DLS(child, goal, limit - 1, path):
            return True

    # Remove node if goal is not found
    path.pop()
    return False


# Starting node and goal node
start = 'A'
goal = 'L'

# Maximum depth limit
limit = 2

# Empty path
path = []

# Call DLS
if DLS(start, goal, limit, path):
    print("Goal Found!")
    print("Path:", " -> ".join(path))
else:
    print("Goal Not Found!")
    
#Task 2:
print("----------------------------------Task 2---------------------------------------------------")
# Iterative Deepening Depth First Search (IDDFS)

# Creating the tree using a dictionary
graph = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'K': ['N', 'M'],
    'F': [],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'I': ['L'],
    'J': [],
    'N': [],
    'M': [],
    'G': [],
    'C': [],
    'H': [],
    'L': []
}

# Depth Limited Search function
def DLS(node, goal, limit, path):

    # Add current node to path
    path.append(node)

    # Check if goal is found
    if node == goal:
        return True

    # Stop if depth limit is reached
    if limit <= 0:
        path.pop()
        return False

    # Visit children
    for child in graph[node]:

        if DLS(child, goal, limit - 1, path):
            return True

    # Remove node if goal is not found
    path.pop()
    return False


# Iterative Deepening Search function
def IDDFS(start, goal, max_depth):

    # Try different depth limits
    for depth in range(max_depth + 1):

        path = []

        print("\nDepth Limit:", depth)

        # Call DLS with current depth
        if DLS(start, goal, depth, path):

            print("Goal Found!")
            print("Path:", " -> ".join(path))
            return True

    print("Goal Not Found!")
    return False


# Starting node and goal node
start = 'A'
goal = 'L'

# Maximum depth
max_depth = 5

# Call IDDFS
IDDFS(start, goal, max_depth)
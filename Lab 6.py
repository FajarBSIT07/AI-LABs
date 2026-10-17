# ------------------------------------------------------------
# Lab 6 -  Task 1
# ------------------------------------------------------------

class Graph:

    def __init__(self):
        self.adj = {}

    # Function to add an edge to the graph
    def addEdge(self, v, w):
        if v not in self.adj:
            self.adj[v] = []
        self.adj[v].append(w)

    # DFS using a Stack
    def DFS(self, start, goal):
        stack = [start]

        # Set of visited nodes 
        visited = set()

        # Keeps the order in which nodes are visited
        order = []

        # Check if stack is empty
        while len(stack) > 0:

            v = stack.pop()
            if v in visited:
                continue
            visited.add(v)
            order.append(v)
            print("Visiting:", v)

            # Check if this is the goal node
            if v == goal:
                print("Goal node", goal, "found!")
                print("DFS order:", " -> ".join(order))
                return True

            neighbours = self.adj.get(v, [])
            for w in reversed(neighbours):
                if w not in visited:
                    stack.append(w)

        print("Goal node", goal, "not found.")
        print("DFS order:", " -> ".join(order))
        return False

a = Graph()

# Children of vetex A
a.addEdge('A', 'B')
a.addEdge('A', 'F')
a.addEdge('A', 'D')
a.addEdge('A', 'E')

# Children of vertex B
a.addEdge('B', 'K')
a.addEdge('B', 'J')

# Children of vertex K
a.addEdge('K', 'N')
a.addEdge('K', 'M')

# Child of vertex D
a.addEdge('D', 'G')

# Children of vertex E
a.addEdge('E', 'C')
a.addEdge('E', 'H')
a.addEdge('E', 'I')

# Child of vertex I
a.addEdge('I', 'L')

print("Depth First Search using Stack (Start = A, Goal = G)")
a.DFS('A', 'Z')
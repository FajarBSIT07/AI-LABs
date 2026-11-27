# Minimax Algorithm
print ("Task : 1 MinMax")
def minimax(node, depth, maximizingPlayer):

    # Check if depth is 0 or node is a leaf
    if depth == 0 or isinstance(node, int):
        return node

    # If it is MAX player's turn
    if maximizingPlayer:
        maxEva = float('-inf')

        # Check each child node
        for child in node:
            eva = minimax(child, depth - 1, False)
            maxEva = max(maxEva, eva)

        return maxEva

    # If it is MIN player's turn
    else:
        minEva = float('inf')

        # Check each child node
        for child in node:
            eva = minimax(child, depth - 1, True)
            minEva = min(minEva, eva)

        return minEva


#  tree 
tree = [
    [[-1, 4], [2, 6]],
    [[-3, -5], [0, 7]]
]

# Initial call
result = minimax(tree, 3, True)

print("Optimal value:", result)

# Alpha-Beta Pruning Algorithm
print("Task 2 : Alpha-Beta pruning")

def minimax(node, depth, maximizingPlayer, alpha, beta):

    # Check if node is a leaf node
    if isinstance(node, int):
        return node

    # If it is MAX player's turn
    if maximizingPlayer:
        bestVal = float('-inf')

        # Check each child node
        for child in node:
            value = minimax(child, depth + 1, False, alpha, beta)

            bestVal = max(bestVal, value)
            alpha = max(alpha, bestVal)

            # Check pruning condition
            if beta <= alpha:
                break

        return bestVal

    # If it is MIN player's turn
    else:
        bestVal = float('inf')

        # Check each child node
        for child in node:
            value = minimax(child, depth + 1, True, alpha, beta)

            bestVal = min(bestVal, value)
            beta = min(beta, bestVal)

            # Check pruning condition
            if beta <= alpha:
                break

        return bestVal


# tree 
tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

# Initial call
result = minimax(tree, 0, True, float('-inf'), float('inf'))

print("Optimal value:", result)
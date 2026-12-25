# Shared things used by all methods
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)   # 0 = empty cell


# All boards we can reach with one move
def neighbours(state):
    i = state.index(0)
    row, col = i // 3, i % 3
    result = []
    for r, c in [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]:
        if 0 <= r < 3 and 0 <= c < 3:
            j = r * 3 + c
            board = list(state)
            board[i], board[j] = board[j], board[i]   # swap
            result.append(tuple(board))
    return result


# Heuristic (Manhattan): how far each tile is from its place
def h(state):
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            g = tile - 1
            total += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
    return total

# DFS: stack (last in, first out) with a depth limit
from puzzle import GOAL, neighbours


def solve(start, limit=30):
    stack = [[start]]                 # each item is a path
    best = {start: 0}                 # fewest moves to reach each board
    expanded = 0

    while stack:
        path = stack.pop()            # newest path
        expanded += 1
        if path[-1] == GOAL:
            return path, expanded

        g = len(path)                 # moves to reach the child
        if g > limit:
            continue

        for child in neighbours(path[-1]):
            if child not in best or g < best[child]:
                best[child] = g
                stack.append(path + [child])

    return None, expanded

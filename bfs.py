# BFS: queue (first in, first out)
from collections import deque
from puzzle import GOAL, neighbours


def solve(start):
    queue = deque([[start]])          # each item is a path
    visited = {start}
    expanded = 0

    while queue:
        path = queue.popleft()        # oldest path
        expanded += 1
        if path[-1] == GOAL:
            return path, expanded

        for child in neighbours(path[-1]):
            if child not in visited:
                visited.add(child)
                queue.append(path + [child])

    return None, expanded

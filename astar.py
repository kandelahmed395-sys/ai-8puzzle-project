# A*: priority = cost so far + heuristic
import heapq
from puzzle import GOAL, neighbours, h


def solve(start):
    queue = [(h(start), [start])]           # (priority, path)
    best = {start: 0}                 # fewest moves to reach each board
    expanded = 0

    while queue:
        _, path = heapq.heappop(queue)    # smallest priority first
        expanded += 1
        if path[-1] == GOAL:
            return path, expanded

        g = len(path)                     # moves to reach the child
        for child in neighbours(path[-1]):
            if child not in best or g < best[child]:
                best[child] = g
                heapq.heappush(queue, (g + h(child), path + [child]))

    return None, expanded

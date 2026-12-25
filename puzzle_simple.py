# 8-Puzzle Solver: BFS, DFS, UCS, Greedy, A*
import heapq
import random
import tkinter as tk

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


# One search function: the only difference is the priority
def solve(start, method):
    order = 0
    queue = [(0, order, [start])]     # (priority, order, path)
    best = {start: 0}                 # fewest moves to reach each board
    expanded = 0

    while queue:
        _, _, path = heapq.heappop(queue)   # smallest priority first
        state = path[-1]
        expanded += 1

        if state == GOAL:
            return path, expanded

        g = len(path)                 # moves to reach the next board
        if method == "DFS" and g > 30:
            continue                  # depth limit

        for child in neighbours(state):
            if child in best and best[child] <= g:
                continue              # already reached in a shorter way
            best[child] = g
            order += 1

            if method == "BFS":
                priority = order      # first in, first out
            elif method == "DFS":
                priority = -order     # last in, first out
            elif method == "UCS":
                priority = g          # cost so far (each move = 1)
            elif method == "Greedy":
                priority = h(child)   # closest to goal
            else:                     # A*
                priority = g + h(child)

            heapq.heappush(queue, (priority, order, path + [child]))

    return None, expanded


# ---------- GUI ----------
def show(state):
    for label, tile in zip(cells, state):
        label.config(text=tile if tile else "")


def set_buttons(value):
    for button in buttons:
        button.config(state=value)


# New board: random moves from the goal, so it is always solvable
def shuffle():
    global start
    start = GOAL
    while h(start) < 8:          # at least 8 moves to solve
        for _ in range(15):
            start = random.choice(neighbours(start))
    show(start)
    info.config(text="Choose a method")


# Use the board typed by the user (0 = empty), example: 123405786
def set_board():
    global start
    text = entry.get().replace(" ", "")
    if sorted(text) != list("012345678"):
        info.config(text="Type the numbers 0 to 8, each one once")
        return
    board = tuple(int(x) for x in text)

    # solvable only if the number of wrong-order pairs is even
    tiles = [x for x in board if x != 0]
    wrong = sum(a > b for i, a in enumerate(tiles) for b in tiles[i+1:])
    if wrong % 2 != 0:
        info.config(text="This board has no solution")
        return

    start = board
    show(start)
    info.config(text="Choose a method")


# Show the solution step by step
def animate(path, step=0):
    show(path[step])
    if step + 1 < len(path):
        window.after(300, animate, path, step + 1)
    else:
        set_buttons("normal")


def run(method):
    set_buttons("disabled")
    path, expanded = solve(start, method)
    if path is None:              # DFS can stop at its depth limit
        info.config(text=f"{method}: no solution within 30 moves")
        set_buttons("normal")
        return
    info.config(text=f"{method}: {len(path)-1} moves, {expanded} nodes")
    animate(path)


window = tk.Tk()
window.title("8-Puzzle")

board_frame = tk.Frame(window)
board_frame.pack(padx=10, pady=10)
cells = []
for i in range(9):
    label = tk.Label(board_frame, font=("Arial", 28), width=3, height=1,
                     relief="raised", borderwidth=3)
    label.grid(row=i // 3, column=i % 3)
    cells.append(label)

button_frame = tk.Frame(window)
button_frame.pack()
buttons = []
for name in ["BFS", "DFS", "UCS", "Greedy", "A*"]:
    b = tk.Button(button_frame, text=name, command=lambda m=name: run(m))
    b.pack(side="left", padx=2)
    buttons.append(b)

new_button = tk.Button(window, text="New Board", command=shuffle)
new_button.pack(pady=5)
buttons.append(new_button)

entry = tk.Entry(window, font=("Arial", 14), width=12, justify="center")
entry.pack()
set_button = tk.Button(window, text="Set Board", command=set_board)
set_button.pack(pady=5)
buttons.append(set_button)

info = tk.Label(window, font=("Arial", 12))
info.pack(pady=5)

shuffle()
window.mainloop()

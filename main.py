# Run this file: GUI for the 8-Puzzle
import random
import tkinter as tk

import astar
import bfs
import dfs
import greedy
import ucs
from puzzle import GOAL, neighbours, h

METHODS = {"BFS": bfs, "DFS": dfs, "UCS": ucs, "Greedy": greedy, "A*": astar}


# ---------- GUI ----------
def show(state):
    for label, tile in zip(cells, state):
        label.config(text=tile if tile else "")


def set_buttons(value):
    for button in buttons:
        button.config(state=value)


# Color the button of the method that is running
def highlight(method):
    for name, button in method_buttons.items():
        if name == method:
            button.config(bg="#4f46e5", fg="white")
        else:
            button.config(bg="SystemButtonFace", fg="black")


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
    highlight(method)
    set_buttons("disabled")
    path, expanded = METHODS[method].solve(start)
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
method_buttons = {}
for name in METHODS:
    b = tk.Button(button_frame, text=name, command=lambda m=name: run(m))
    b.pack(side="left", padx=2)
    buttons.append(b)
    method_buttons[name] = b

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

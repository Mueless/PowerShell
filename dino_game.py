"""
Dino Jump - graphical desktop game
Requires Python 3 with Tkinter (normally included with the Windows installer).
Controls: SPACE / UP = jump, R = restart, ESC = quit.
"""

import tkinter as tk
import random

WIDTH = 800
HEIGHT = 360
GROUND_Y = 285

class DinoGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Dino Jump")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT,
            bg="#f7f7f7", highlightthickness=0
        )
        self.canvas.pack()

        self.canvas.bind("<space>", self.jump)
        self.canvas.bind("<Up>", self.jump)
        self.canvas.bind("<KeyPress-r>", self.restart)
        self.canvas.bind("<KeyPress-R>", self.restart)
        self.canvas.bind("<Escape>", lambda event: self.root.destroy())
        self.canvas.focus_set()

        self.restart()
        self.tick()

    def restart(self, event=None):
        self.score = 0
        self.speed = 7
        self.dino_y = GROUND_Y - 48
        self.dino_vy = 0

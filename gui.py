import tkinter as tk
from game_logic import Game2048

class Game2048GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("2048 Game")
        self.game = Game2048()
        self.cells = [[None] * self.game.size for _ in range(self.game.size)]
        self.create_board()
        self.update_board()
        self.root.bind("<Key>", self.key_handler)

    def create_board(self):
        background = tk.Frame(self.root, bg="#bbada0", bd=10)
        background.grid(sticky="nsew")

        for r in range(self.game.size):
            for c in range(self.game.size):
                cell = tk.Frame(
                    background,
                    bg="#cdc1b4",
                    width=100,
                    height=100
                )
                cell.grid(row=r, column=c, padx=5, pady=5)
                label = tk.Label(
                    cell,
                    text="",
                    bg="#cdc1b4",
                    justify="center",
                    font=("Helvetica", 24, "bold"),
                    width=4,
                    height=2
                )
                label.grid()
                self.cells[r][c] = label

        self.score_label = tk.Label(
            self.root, text="Score: 0", font=("Helvetica", 18, "bold")
        )
        self.score_label.grid(pady=10)

    def update_board(self):
        color_map = {
            0: "#cdc1b4",
            2: "#eee4da",
            4: "#ede0c8",
            8: "#f2b179",
            16: "#f59563",
            32: "#f67c5f",
            64: "#f65e3b",
            128: "#edcf72",
            256: "#edcc61",
            512: "#edc850",
            1024: "#edc53f",
            2048: "#edc22e"
        }

        for r in range(self.game.size):
            for c in range(self.game.size):
                value = self.game.board[r][c]
                label = self.cells[r][c]
                label.config(
                    text=str(value) if value != 0 else "",
                    bg=color_map.get(value, "#3c3a32"),
                    fg="#776e65" if value <= 4 else "#f9f6f2"
                )

        self.score_label.config(text=f"Score: {self.game.score}")
        self.root.update_idletasks()

        if not self.game.can_move():
            self.game_over()

    def key_handler(self, event):
        key = event.keysym
        if key == "Up":
            self.game.move_up()
        elif key == "Down":
            self.game.move_down()
        elif key == "Left":
            self.game.move_left()
        elif key == "Right":
            self.game.move_right()
        self.update_board()

    def game_over(self):
        over = tk.Toplevel(self.root)
        over.title("Game Over")
        tk.Label(over, text="Game Over!", font=("Helvetica", 20, "bold")).pack(pady=10)
        tk.Label(over, text=f"Final Score: {self.game.score}", font=("Helvetica", 16)).pack(pady=5)
        tk.Button(over, text="OK", command=self.root.destroy).pack(pady=10)

import tkinter as tk
from itertools import cycle


class Game(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Tic-Tac-Toe")
        self.resizable(False, False)

        #player data
        self.players = cycle([("X", "blue"), ("O", "green")])
        self.player = next(self.players)

        #board data
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = {}

        self.label = tk.Label(self, text="X's turn", font=("Arial", 20))
        self.label.pack(pady=10)

        self.make_board()

    def make_board(self):
        frame = tk.Frame(self)
        frame.pack()

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    frame,
                    text="",
                    font=("Arial", 36),
                    width=3,
                    height=1,
                    command=lambda r=r, c=c: self.click(r, c)
                )
                btn.grid(row=r, column=c, padx=5, pady=5)
                self.buttons[(r, c)] = btn

    def click(self, r, c):
        if self.board[r][c] != "":
            return

        letter, color = self.player
        self.board[r][c] = letter
        self.buttons[(r, c)].config(text=letter, fg=color)

        if self.win(letter):
            self.label.config(text=f"{letter} wins!", fg=color)
            self.stop()
        elif self.tie():
            self.label.config(text="Tie game", fg="red")
        else:
            self.player = next(self.players)
            self.label.config(text=f"{self.player[0]}'s turn", fg="black")

    def win(self, letter):
        b = self.board

        for i in range(3):
            if all(b[i][j] == letter for j in range(3)):
                return True
            if all(b[j][i] == letter for j in range(3)):
                return True

        if all(b[i][i] == letter for i in range(3)):
            return True
        if all(b[i][2 - i] == letter for i in range(3)):
            return True

        return False

    def tie(self):
        return all(cell for row in self.board for cell in row)

    def stop(self):
        for btn in self.buttons.values():
            btn.config(state="disabled")


if __name__ == "__main__":
    Game().mainloop()

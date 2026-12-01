import tkinter as tk
from tkinter import messagebox
from game.logic import TicTacToeGame

class TicTacToeWindow:
    """Graphical interface for Tic-Tac-Toe using tkinter."""

    def __init__(self, game: TicTacToeGame) -> None:
        self.game = game
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")
        self.buttons: list[list[tk.Button]] = []
        self._setup_grid()

    def _setup_grid(self) -> None:
        """Initializes the 3x3 button grid."""
        for row in range(3):
            button_row = []
            for col in range(3):
                btn = tk.Button(
                    self.root,
                    text="",
                    font=('Arial', 24),
                    height=2,
                    width=5,
                    command=lambda r=row, c=col: self._handle_click(r, c)
                )
                btn.grid(row=row, column=col)
                button_row.append(btn)
            self.buttons.append(button_row)

    def _handle_click(self, row: int, col: int) -> None:
        """Processes a button click, updates state, and renders changes."""
        current_player = self.game.current_player
        if self.game.make_move(row, col):
            self.buttons[row][col].config(text=current_player)
            self._check_game_status()

    def _check_game_status(self) -> None:
        """Checks for win or tie and displays outcome."""
        if self.game.game_over:
            if self.game.winner:
                messagebox.showinfo("Game Over", f"Player {self.game.winner} wins!")
            else:
                messagebox.showinfo("Game Over", "It's a tie!")
            self.root.destroy()

    def run(self) -> None:
        """Starts the main event loop."""
        self.root.mainloop()
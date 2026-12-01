import tkinter as tk
from tkinter import messagebox
from game.engine import TicTacToeEngine

class TicTacToeGUI:
    """
    Tkinter graphical user interface for Tic-Tac-Toe.
    Handles user interaction and visual board updates using the game engine.
    """

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.engine = TicTacToeEngine()
        self.buttons: list[list[tk.Button]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Initializes the UI components."""
        for row in range(3):
            button_row = []
            for col in range(3):
                btn = tk.Button(
                    self.root,
                    text=" ",
                    font=("Helvetica", 24, "bold"),
                    height=2,
                    width=5,
                    command=lambda r=row, c=col: self._handle_click(r, c)
                )
                btn.grid(row=row, column=col)
                button_row.append(btn)
            self.buttons.append(button_row)

        self.reset_button = tk.Button(
            self.root,
            text="Reset Game",
            font=("Helvetica", 12),
            command=self._reset_game
        )
        self.reset_button.grid(row=3, column=0, columnspan=3, sticky="ew")

    def _handle_click(self, row: int, col: int) -> None:
        """Handles grid button clicks."""
        current_player = self.engine.current_player
        if self.engine.make_move(row, col):
            self.buttons[row][col].config(text=current_player)
            
            if self.engine.game_over:
                if self.engine.winner:
                    messagebox.showinfo("Game Over", f"Player {self.engine.winner} wins!")
                else:
                    messagebox.showinfo("Game Over", "It's a Draw!")

    def _reset_game(self) -> None:
        """Resets the engine and updates UI."""
        self.engine.reset()
        for row in range(3):
            for col in range(3):
                self.buttons[row][col].config(text=" ")
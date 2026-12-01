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
        """Initializes the mode selection and then the 3x3 button grid (hidden)."""
        self.mode_frame = tk.Frame(self.root)
        self.mode_frame.pack()

        tk.Label(self.mode_frame, text="Select Game Mode:", font=('Arial', 16)).pack(pady=10)
        
        tk.Button(
            self.mode_frame,
            text="Player vs Player",
            font=('Arial', 12),
            command=lambda: self._start_game("PVP")
        ).pack(pady=5)
        
        tk.Button(
            self.mode_frame,
            text="Player vs Computer",
            font=('Arial', 12),
            command=lambda: self._start_game("PVC")
        ).pack(pady=5)

        self.game_frame = tk.Frame(self.root)
        
        for row in range(3):
            button_row = []
            for col in range(3):
                btn = tk.Button(
                    self.game_frame,
                    text="",
                    font=('Arial', 24),
                    height=2,
                    width=5,
                    command=lambda r=row, c=col: self._handle_click(r, c)
                )
                btn.grid(row=row, column=col)
                button_row.append(btn)
            self.buttons.append(button_row)

    def _start_game(self, mode: str) -> None:
        """Sets game mode and switches view to the grid."""
        self.game.game_mode = mode
        self.mode_frame.pack_forget()
        self.game_frame.pack()

    def _handle_click(self, row: int, col: int) -> None:
        """Processes a button click, updates state via move execution, and renders changes."""
        moves = self.game.execute_turn(row, col)
        
        for r, c, player in moves:
            self.buttons[r][c].config(text=player)
            
        if moves:
            self._check_game_status()
            
            if self.game.game_mode == "PVC" and not self.game.game_over:
                self.root.after(500, self._perform_computer_move)

    def _perform_computer_move(self) -> None:
        """Executes computer move and updates UI."""
        moves = self.game.execute_computer_turn()
        
        for r, c, player in moves:
            self.buttons[r][c].config(text=player)
            
        if moves:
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

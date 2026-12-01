from typing import List, Optional

class TicTacToeEngine:
    """
    Logic engine for a 3x3 Tic-Tac-Toe game.
    Manages board state, player turns, and win/draw conditions.
    """

    def __init__(self) -> None:
        self.board: List[List[Optional[str]]] = [[None for _ in range(3)] for _ in range(3)]
        self.current_player: str = "X"
        self.winner: Optional[str] = None
        self.game_over: bool = False

    def make_move(self, row: int, col: int) -> bool:
        """
        Attempts to place the current player's mark at the specified position.
        Returns True if the move was successful, False otherwise.
        """
        if self.game_over or self.board[row][col] is not None:
            return False

        self.board[row][col] = self.current_player
        if self._check_win(row, col):
            self.winner = self.current_player
            self.game_over = True
        elif self._check_draw():
            self.game_over = True
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
        return True

    def _check_win(self, row: int, col: int) -> bool:
        """Checks if the current move results in a win."""
        player = self.current_player

        # Check row
        if all(self.board[row][c] == player for c in range(3)):
            return True
        # Check column
        if all(self.board[r][col] == player for r in range(3)):
            return True
        # Check diagonals
        if row == col and all(self.board[i][i] == player for i in range(3)):
            return True
        if row + col == 2 and all(self.board[i][2 - i] == player for i in range(3)):
            return True

        return False

    def _check_draw(self) -> bool:
        """Checks if the game resulted in a draw (board is full)."""
        return all(cell is not None for row in self.board for cell in row)

    def reset(self) -> None:
        """Resets the game state to start a new game."""
        self.board = [[None for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.winner = None
        self.game_over = False
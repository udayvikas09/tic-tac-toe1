from typing import List, Optional

class TicTacToeGame:
    """Class managing state and rules for a Tic-Tac-Toe game."""

    def __init__(self) -> None:
        self.board: List[List[str]] = [["" for _ in range(3)] for _ in range(3)]
        self.current_player: str = "X"
        self.winner: Optional[str] = None
        self.game_over: bool = False

    def make_move(self, row: int, col: int) -> bool:
        """
        Attempts to make a move at the specified coordinates.
        Updates board state, winner, and current player if successful.

        Args:
            row: The row index (0-2).
            col: The column index (0-2).

        Returns:
            bool: True if move was valid and accepted, False otherwise.
        """
        if self.game_over or self.board[row][col] != "":
            return False

        self.board[row][col] = self.current_player
        
        if self._check_win(row, col):
            self.winner = self.current_player
            self.game_over = True
        elif self._check_tie():
            self.game_over = True
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            
        return True

    def _check_win(self, row: int, col: int) -> bool:
        """Internal check to see if the current move caused a win condition."""
        player = self.current_player
        
        if all(self.board[row][c] == player for c in range(3)):
            return True
            
        if all(self.board[r][col] == player for r in range(3)):
            return True
            
        if row == col:
            if all(self.board[i][i] == player for i in range(3)):
                return True
                
        if row + col == 2:
            if all(self.board[i][2-i] == player for i in range(3)):
                return True
                
        return False

    def _check_tie(self) -> bool:
        """Internal check to see if the board is filled without a winner."""
        return all(cell != "" for row in self.board for cell in row)

    def reset(self) -> None:
        """Resets the game state back to starting conditions."""
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.current_player = "X"
        self.winner = None
        self.game_over = False
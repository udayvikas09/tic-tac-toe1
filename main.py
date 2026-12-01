from game.logic import TicTacToeGame
from ui.window import TicTacToeWindow

def main() -> None:
    """Entry point for the Tic-Tac-Toe application."""
    game = TicTacToeGame()
    window = TicTacToeWindow(game)
    window.run()

if __name__ == "__main__":
    main()
from io import StringIO
from unittest.mock import patch
import chess
import unittest
from ui import render, get_move, start


class TestUI(unittest.TestCase):
    def test_render_displays_all_characters(self):
        """
        Test CLI rendering all chess characters
        """
        board = chess.Board(chess.STARTING_FEN)
        black_pieces = "♖♘♗♕♔♙"
        white_pieces = "♜♞♝♛♚♟"
        ranks = "12345678"
        files = "abcdefgh"

        display = render(board)
        for char in black_pieces + white_pieces + ranks + files:
            self.assertIn(char, display)

    @patch("ui.input", return_value="e2e4")
    def test_get_move(self, _):
        """
        Test CLI accepting a move via stdin
        """
        board = chess.Board(chess.STARTING_FEN)
        legal_move = get_move(board)
        self.assertIn(legal_move, list(board.legal_moves))

    @patch("ui.get_depth", return_value=1)
    @patch("ui.next_move")
    @patch("ui.input", side_effect=["w", "f2f3", "g2g4"])
    def test_engine_checkmate_ends_game(self, _input, mock_next_move, _depth):
        """
        Test the result is shown when the engine's move ends the game
        """
        # Fool's mate, with the engine playing black
        mock_next_move.side_effect = [
            chess.Move.from_uci("e7e5"),
            chess.Move.from_uci("d8h4"),
        ]
        with patch("sys.stdout", new=StringIO()) as patched_output:
            start()
        self.assertIn("Result: [w] 0-1 [b]", patched_output.getvalue())

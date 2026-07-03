import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class CheckWinnerTests(unittest.TestCase):
    def test_detects_row_winner(self):
        board = ["X", "X", "X", " ", "O", " ", "O", " ", " "]

        self.assertEqual(main.check_winner(board), "X")

    def test_detects_column_winner(self):
        board = ["O", "X", " ", "O", "X", " ", "O", " ", "X"]

        self.assertEqual(main.check_winner(board), "O")

    def test_detects_diagonal_winner(self):
        board = ["X", "O", " ", "O", "X", " ", " ", " ", "X"]

        self.assertEqual(main.check_winner(board), "X")

    def test_detects_draw(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]

        self.assertEqual(main.check_winner(board), "draw")

    def test_returns_none_when_game_is_not_finished(self):
        board = ["X", "O", "X", " ", "O", " ", " ", " ", " "]

        self.assertIsNone(main.check_winner(board))


class BoardOutputTests(unittest.TestCase):
    def test_print_board_shows_marks_and_empty_cell_numbers(self):
        board = ["X", " ", " ", " ", "O", " ", " ", " ", " "]
        output = io.StringIO()

        with redirect_stdout(output):
            main.print_board(board)

        printed_board = output.getvalue()
        self.assertIn(" X | 2 | 3", printed_board)
        self.assertIn(" 4 | O | 6", printed_board)
        self.assertIn("---+---+---", printed_board)


class AskMoveTests(unittest.TestCase):
    def test_ask_move_retries_until_free_cell_is_selected(self):
        board = ["X", " ", " ", " ", " ", " ", " ", " ", " "]
        output = io.StringIO()

        with patch("builtins.input", side_effect=["abc", "10", "1", "2"]):
            with redirect_stdout(output):
                move = main.ask_move(board, "O")

        self.assertEqual(move, 1)


if __name__ == "__main__":
    unittest.main()

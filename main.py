def print_board(board):
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            index = row * 3 + col
            cells.append(board[index] if board[index] != " " else str(index + 1))
        print(" " + " | ".join(cells))
        if row < 2:
            print("---+---+---")
    print()


def check_winner(board):
    winning_lines = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    for first, second, third in winning_lines:
        if board[first] == board[second] == board[third] != " ":
            return board[first]

    if " " not in board:
        return "draw"

    return None


def ask_move(board, player):
    while True:
        move = input(f"Игрок {player}, выберите клетку (1-9): ").strip()

        if not move.isdigit():
            print("Введите число от 1 до 9.")
            continue

        cell = int(move)
        if cell < 1 or cell > 9:
            print("Клетка должна быть от 1 до 9.")
            continue

        index = cell - 1
        if board[index] != " ":
            print("Эта клетка уже занята.")
            continue

        return index


def play_game():
    board = [" "] * 9
    current_player = "X"

    print("Крестики-нолики")
    print("Игроки ходят по очереди. Выберите номер свободной клетки.")

    while True:
        print_board(board)
        move_index = ask_move(board, current_player)
        board[move_index] = current_player

        result = check_winner(board)
        if result == "draw":
            print_board(board)
            print("Ничья!")
            break

        if result is not None:
            print_board(board)
            print(f"Победил игрок {result}!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()

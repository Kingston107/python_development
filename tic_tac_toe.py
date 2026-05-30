def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board, player):
    winning_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6],
    ]

    for positions in winning_positions:
        if board[positions[0]] == board[positions[1]] == board[positions[2]] == player:
            return True

    return False


def is_draw(board):
    for spot in board:
        if spot not in ["X", "O"]:
            return False
    return True


def play_game():
    board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    current_player = "X"

    print("Welcome to Tic Tac Toe!")
    print("Player X goes first.")
    print_board(board)

    while True:
        choice = input(f"Player {current_player}, choose a position (1-9): ")

        if not choice.isdigit():
            print("Please enter a number from 1 to 9.")
            continue

        position = int(choice) - 1

        if position < 0 or position > 8:
            print("That position is not on the board. Choose 1 to 9.")
            continue

        if board[position] in ["X", "O"]:
            print("That spot is already taken. Try again.")
            continue

        board[position] = current_player
        print_board(board)

        if check_winner(board, current_player):
            print(f"Player {current_player} wins!")
            break

        if is_draw(board):
            print("It's a draw!")
            break

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"


if __name__ == "__main__":
    play_game()
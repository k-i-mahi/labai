# Minimax Algorithm Example
# Game: Tic-Tac-Toe
# AI = X
# Human = O

board = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
]


def print_board():
    print()
    for i in range(3):
        print(" " + " | ".join(board[i]))
        if i < 2:
            print("---|---|---")
    print()


def moves_left():
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                return True
    return False


def evaluate():
    # Check rows
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != ' ':
            if board[i][0] == 'X':
                return 10
            else:
                return -10

    # Check columns
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] != ' ':
            if board[0][j] == 'X':
                return 10
            else:
                return -10

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != ' ':
        if board[0][0] == 'X':
            return 10
        else:
            return -10

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != ' ':
        if board[0][2] == 'X':
            return 10
        else:
            return -10

    return 0


def minimax(is_max):
    score = evaluate()

    # AI wins
    if score == 10:
        return score

    # Human wins
    if score == -10:
        return score

    # Draw
    if not moves_left():
        return 0

    if is_max:
        best = -1000

        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'

                    best = max(best, minimax(False))

                    board[i][j] = ' '

        return best

    else:
        best = 1000

        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'

                    best = min(best, minimax(True))

                    board[i][j] = ' '

        return best


def find_best_move():
    best_val = -1000
    best_move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'X'

                move_val = minimax(False)

                board[i][j] = ' '

                if move_val > best_val:
                    best_val = move_val
                    best_move = (i, j)

    return best_move


def main():
    print("Tic Tac Toe - Minimax AI")
    print("You are O, Computer is X")

    while True:
        print_board()

        # Human move
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))

        if row < 0 or row > 2 or col < 0 or col > 2 or board[row][col] != ' ':
            print("Invalid move!")
            continue

        board[row][col] = 'O'

        if evaluate() == -10:
            print_board()
            print("You win!")
            break

        if not moves_left():
            print_board()
            print("Draw!")
            break

        # AI move
        best_move = find_best_move()
        board[best_move[0]][best_move[1]] = 'X'

        print(f"Computer played: {best_move}")

        if evaluate() == 10:
            print_board()
            print("Computer wins!")
            break

        if not moves_left():
            print_board()
            print("Draw!")
            break


if __name__ == "__main__":
    main()
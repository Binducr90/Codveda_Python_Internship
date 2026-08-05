def print_board(board):
    for row in board:
        print(" ".join("Q" if col else "." for col in row))
    print()


def is_safe(board, row, col, n):
    # Check left side
    for i in range(col):
        if board[row][i]:
            return False

    # Check upper diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j]:
            return False
        i -= 1
        j -= 1

    # Check lower diagonal
    i, j = row, col
    while i < n and j >= 0:
        if board[i][j]:
            return False
        i += 1
        j -= 1

    return True


def solve(board, col, n):
    if col == n:
        print("\nSolution Found:\n")
        print_board(board)
        return True

    for i in range(n):
        if is_safe(board, i, col, n):
            board[i][col] = 1

            if solve(board, col + 1, n):
                return True

            board[i][col] = 0

    return False


def main():
    n = int(input("Enter the value of N: "))

    board = [[0 for _ in range(n)] for _ in range(n)]

    if not solve(board, 0, n):
        print("No solution exists.")


if __name__ == "__main__":
    main()
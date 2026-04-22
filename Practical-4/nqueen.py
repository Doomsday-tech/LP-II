def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve_nqueens(n):
    board = [-1] * n

    def backtrack(row):
        if row == n:
            print(board)
            return True

        for col in range(n):
            if is_safe(board, row, col, n):
                board[row] = col
                if backtrack(row + 1):
                    return True
        return False

    backtrack(0)


n = 4
solve_nqueens(n)
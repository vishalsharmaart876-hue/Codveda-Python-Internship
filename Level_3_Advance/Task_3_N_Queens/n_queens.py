
def solve(board, row, n):
    if row == n:
        for r in board:
            print(" ".join(r))
        print()
        return 1

    count = 0

    for col in range(n):
        safe = True

        # Check column and diagonals
        for i in range(row):
            if board[i][col] == "Q":
                safe = False

            if (col - (row - i) >= 0 and
                board[i][col - (row - i)] == "Q"):
                safe = False

            if (col + (row - i) < n and
                board[i][col + (row - i)] == "Q"):
                safe = False

        if safe:
            board[row][col] = "Q"
            count += solve(board, row + 1, n)
            board[row][col] = "."

    return count


n = int(input("Enter N: "))

if n > 0:
    board = [["." for _ in range(n)] for _ in range(n)]
    print("Total Solutions:", solve(board, 0, n))
else:
    print("Enter a positive number")

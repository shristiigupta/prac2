def solve_8_queens():
    N = 8
    board = [-1] * N  # board[row] = column where queen is placed
    solutions = []

    def is_safe(row, col):
        for prev_row in range(row):
            prev_col = board[prev_row]
            # Same column or diagonal
            if (
                prev_col == col or
                abs(prev_col - col) == abs(prev_row - row)
            ):
                return False
        return True

    def backtrack(row):
        if row == N:
            solutions.append(board.copy())
            return

        for col in range(N):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1  # reset

    backtrack(0)
    return solutions


def print_solutions(solutions):
    for idx, sol in enumerate(solutions, 1):
        print(f"Solution {idx}:")
        for row in sol:
            line = ["Q" if i == row else "." for i in range(8)]
            print(" ".join(line))
        print()


if __name__ == "__main__":
    sols = solve_8_queens()
    print(f"Total solutions: {len(sols)}\n")
    print_solutions(sols)

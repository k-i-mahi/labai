# ==========================================================
# CONSTRAINT SATISFACTION PROBLEMS (CSP) - PYTHON CODE
# Includes:
# 1. Map Coloring (3 Colors)
# 2. N-Queens Problem
# 3. Sudoku Solver
# Uses Backtracking
# ==========================================================

# ==========================================================
# 1. MAP COLORING (3 COLORS)
# ==========================================================

colors = ['Red', 'Green', 'Blue']

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}


def is_safe(region, color, assignment):
    for neighbor in graph[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def map_coloring(assignment={}):
    if len(assignment) == len(graph):
        return assignment

    for region in graph:
        if region not in assignment:
            current = region
            break

    for color in colors:
        if is_safe(current, color, assignment):
            assignment[current] = color

            result = map_coloring(assignment)
            if result:
                return result

            del assignment[current]

    return None


# ==========================================================
# 2. N-QUEENS PROBLEM
# ==========================================================

N = 4


def is_valid(board, row, col):
    # Check same column
    for i in range(row):
        if board[i] == col:
            return False

    # Check diagonals
    for i in range(row):
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


def solve_nqueen(board, row):
    if row == N:
        return True

    for col in range(N):
        if is_valid(board, row, col):
            board[row] = col

            if solve_nqueen(board, row + 1):
                return True

            board[row] = -1

    return False


def n_queens():
    board = [-1] * N

    if solve_nqueen(board, 0):
        return board
    return None


# ==========================================================
# 3. SUDOKU SOLVER
# ==========================================================

grid = [
    [3, 0, 6, 5, 0, 8, 4, 0, 0],
    [5, 2, 0, 0, 0, 0, 0, 0, 0],
    [0, 8, 7, 0, 0, 0, 0, 3, 1],
    [0, 0, 3, 0, 1, 0, 0, 8, 0],
    [9, 0, 0, 8, 6, 3, 0, 0, 5],
    [0, 5, 0, 0, 9, 0, 6, 0, 0],
    [1, 3, 0, 0, 0, 0, 2, 5, 0],
    [0, 0, 0, 0, 0, 0, 0, 7, 4],
    [0, 0, 5, 2, 0, 6, 3, 0, 0]
]


def find_empty():
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None


def valid(num, row, col):
    # Row check
    for j in range(9):
        if grid[row][j] == num:
            return False

    # Column check
    for i in range(9):
        if grid[i][col] == num:
            return False

    # Box check
    box_row = row - row % 3
    box_col = col - col % 3

    for i in range(3):
        for j in range(3):
            if grid[box_row + i][box_col + j] == num:
                return False

    return True


def solve_sudoku():
    empty = find_empty()

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if valid(num, row, col):
            grid[row][col] = num

            if solve_sudoku():
                return True

            grid[row][col] = 0

    return False


# ==========================================================
# DRIVER CODE
# ==========================================================

print("===== MAP COLORING =====")
print(map_coloring())

print("\n===== N QUEENS =====")
print(n_queens())   # index=row, value=column

print("\n===== SUDOKU =====")
if solve_sudoku():
    for row in grid:
        print(row)
else:
    print("No solution")
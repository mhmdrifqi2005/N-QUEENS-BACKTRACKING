import time
import os

N = 4

board = [["." for _ in range(N)] for _ in range(N)]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def print_board():

    clear()
    print("Visualisasi Backtracking N-Queens\n")

    for row in board:
        for col in row:
            if col == "Q":
                print("\033[91mQ\033[0m", end=" ")
            else:
                print(".", end=" ")
        print()
    print()

def is_safe(row, col):

    for i in range(col):
        if board[row][i] == "Q":
            return False

    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == "Q":
            return False
        i += 1
        j -= 1

    return True


def solve(col):

    if col >= N:
        return True

    for i in range(N):

        if is_safe(i, col):

            board[i][col] = "Q"
            print_board()
            print(f"Menempatkan Queen di ({i},{col})")
            time.sleep(1)

            if solve(col + 1):
                return True

            board[i][col] = "."
            print_board()
            print(f"Backtracking dari ({i},{col})")
            time.sleep(1)

    return False


print("Memulai algoritma Backtracking...\n")
time.sleep(1)

if solve(0):
    print("\nSolusi ditemukan!")
else:
    print("\nTidak ada solusi")
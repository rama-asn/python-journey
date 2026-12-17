# test 1
board = [[1, 2, 3], [4, "x", 6], [7, 8, 9]]



def make_list_of_free_fields(board):
    free = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ("O", "X"):
                free.append((row,col))
    return free


def display_board(board):
    for row in range(3):
        print("+-------" * 3 + "+")
        print("|       " * 3 + "|")
        for col in range(3):
            print(f"|   {board[row][col]}   ", end="")
        print("|")
        print("|       " * 3 + "|")
    print("+-------" * 3 + "+")


def number_to_position(n):
    row = (n - 1) // 3
    column = (n - 1) % 3
    return (row, column)

def read_number():
    while True:
        try:
            move = int(input("Enter your move (1-9): "))
            if move > 0 and move < 10:
                return move
            else:
                print("Number must be 1-9")
        except ValueError:
            print("Invalid Input")

def enter_move(board):
    while True:
        move = read_number()
        row, column = number_to_position(move)
        # 1. cek: apakah (row, column) ada di daftar kotak kosong?
        #    - kalau ya: isi board dengan 'O' lalu keluar dari fungsi
        #    - kalau tidak: cetak pesan, lalu ulangi

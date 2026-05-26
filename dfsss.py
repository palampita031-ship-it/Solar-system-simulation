def ttt():
    board = [' '] * 9
    for i in range(9):
        move = int(input("Move (0-8): "))
        board[move] = 'X' if i % 2 == 0 else 'O'
        print(board[0:3], board[3:6], board[6:9])
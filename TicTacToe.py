import math
board = [" " for _ in range(9)]
def printb():
    print()
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} ")
        if i < 2:
            print("---|---|---")
    print()
def printp():
    print("Board Positions:")
    print(" 1 | 2 | 3 ")
    print("---|---|---")
    print(" 4 | 5 | 6 ")
    print("---|---|---")
    print(" 7 | 8 | 9 ")
    print()

def check_winner(tttplayer):
    win_patterns = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pattern in win_patterns:
        if all(board[pos] == tttplayer for pos in pattern):
            return True
    return False
def tie():
    return " " not in board
def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if tie():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score
def ai_move():
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"

def player():
    while True:
        try:
            pos = int(input("Enter your move (1-9): ")) - 1
            if pos < 0 or pos > 8:
                print("Invalid position!")
            elif board[pos] != " ":
                print("Position already occupied!")
            else:
                board[pos] = "X"
                break
        except ValueError:
            print("Please enter a number.")
def play():
    print("=== TIC-TAC-TOE AI ===")
    print("You = X")
    print("AI = O\n")
    printp()
    while True:
        printb()

        tttplayer()

        if check_winner("X"):
            printb()
            print("🎉 You Win!")
            break

        if tie():
            printb()
            print("It's a Draw!")
            break

        print("\nAI is thinking...\n")
        ai_move()

        if check_winner("O"):
            printb()
            print("🤖 AI Wins!")
            break

        if tie():
            printb()
            print("It's a Draw!")
            break

play()

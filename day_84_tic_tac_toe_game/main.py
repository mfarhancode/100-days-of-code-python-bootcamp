from itertools import combinations

def display_board(board):
    print("---------")
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print("---------")

# winnnig combinations
combos = ((0,1,2),
          (0,4,8),
          (0,3,6),
          (1,4,7),
          (2,5,8),
          (2,4,6),
          (3,4,5),
          (6,7,8))

# check combo

def check_X_combo(board):
    indexes = [i for i in range(len(board)) if board[i] == 'X']
    # print(indexes)
    # make tuples of combos, check if it is correct combo
    n = len(indexes)
    if n >= 3:
        existing_combos = list(combinations(indexes, 3))
        # print(existing_combos)
        for c in existing_combos:
            if c in combos:
                return True
    return False

def check_O_combo(board):
    indexes = [i for i in range(len(board)) if board[i] == 'O']
    # print(indexes)
    # make tuples of combos, check if it is correct combo
    n = len(indexes)
    if n >= 3:
        existing_combos = list(combinations(indexes, 3))
        # print(existing_combos)
        for c in existing_combos:
            if c in combos:
                return True
    return False

def check_draw(board):
    for i in range(1,10):
        if str(i) in board:
            return False
    return True

def play_round():
    global p1_score, p2_score
    board = ["1","2","3",
            "4","5","6",
            "7","8","9"]
    display_board(board)
    while True:
        print("Player 1: X")
        print("Player 2: O")
        print()
        ask_p1 = True
        while ask_p1:
            try:
                p_1 = int(input("Player 1 --> Enter number (1-9): "))
                if p_1 in range(1,10):
                    index = p_1 - 1
                    if board[index] != "O":
                        if board[index] != "X":
                            board[index] = "X"
                            ask_p1 = False
                        else:
                            print("Try again. This position already has X.")
                    else:
                        print("Try again. This position has O.")
                else:
                    print("Try again. Enter number within 1 to 9.")
            except ValueError:
                print("Try again. Enter numeric value only (1-9)")
        display_board(board)

        if check_X_combo(board):
            print("PLAYER 1 WON")
            p1_score += 1
            break
        if check_draw(board):
            print("GAME DRAWN")
            break
        print()
        ask_p2 = True
        while ask_p2:
            try:
                p_2 = int(input("Player 2 --> Enter number (1-9): "))
                if p_2 in range(1,10):
                    index = p_2 - 1
                    if board[index] != "X":
                        if board[index] != "O":
                            board[index] = "O"
                            ask_p2 = False
                        else:
                            print("Try again. This position already has O.")
                    else:
                        print("Try again. This position has X.")
                else:
                    print("Try again. Enter number within 1 to 9.")
            except ValueError:
                print("Try again. Enter numeric value only (1-9)")
        display_board(board)
        if check_O_combo(board):
            print("PLAYER 2 WON")
            p2_score += 2
            break
        if check_draw(board):
            print("GAME DRAWN")
            break

def play_game():
    global p1_score,p2_score
    print("WELCOME!! Enjoy the game!!")
    p1_score = 0 
    p2_score = 0
    while True:
        play_round()
        print("---Score Board---")
        print(f"Player 1: {p1_score} | Player 2: {p2_score}")
        play_again = input("Play again? (y or n): ").lower().strip()
        if play_again == 'n':
            print("See you again!!")
            break
play_game()
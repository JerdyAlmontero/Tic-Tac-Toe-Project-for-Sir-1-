
import random

winning_combinations = [
    ["a1","a2","a3"], ["b1","b2","b3"], ["c1","c2","c3"],
    ["a1","b1","c1"], ["a2","b2","c2"], ["a3","b3","c3"],
    ["a1","b2","c3"], ["a3","b2","c1"]
]

def create_board():
    return {
        "a1": " ", "a2": " ", "a3": " ",
        "b1": " ", "b2": " ", "b3": " ",
        "c1": " ", "c2": " ", "c3": " "
    }

def print_board(board):
    print()
    print("   1   2   3")
    print(f"a  {board['a1']} | {board['a2']} | {board['a3']}")
    print("  -----------")
    print(f"b  {board['b1']} | {board['b2']} | {board['b3']}")
    print("  -----------")
    print(f"c  {board['c1']} | {board['c2']} | {board['c3']}")
    print()

def make_move(board, move, player):
    if move in board and board[move] == " ":
        board[move] = player
        return True
    return False

def check_winner(board):
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != " ":
            return board[combo[0]]
    if all(space != " " for space in board.values()):
        return "Draw"
    return None

def easy_clanker(board):
    empty = [k for k in board if board[k] == " "]
    return random.choice(empty)

def find_winning_move(board, player):
    for combo in winning_combinations:
        values = [board[pos] for pos in combo]
        if values.count(player) == 2 and values.count(" ") == 1:
            return combo[values.index(" ")]
    return None

def medium_clanker(board):
    win = find_winning_move(board, "o")
    if win:
        return win
    block = find_winning_move(board, "x")
    if block:
        return block
    return easy_clanker(board)

def minimax(board, is_max):
    winner = check_winner(board)
    if winner == "o":
        return 1
    if winner == "x":
        return -1
    if winner == "Draw":
        return 0

    if is_max:
        best = -100
        for key in board:
            if board[key] == " ":
                board[key] = "o"
                score = minimax(board, False)
                board[key] = " "
                best = max(best, score)
        return best
    else:
        best = 100
        for key in board:
            if board[key] == " ":
                board[key] = "x"
                score = minimax(board, True)
                board[key] = " "
                best = min(best, score)
        return best

def hard_clanker(board):
    best_score = -100
    best_move = None
    for key in board:
        if board[key] == " ":
            board[key] = "o"
            score = minimax(board, False)
            board[key] = " "
            if score > best_score:
                best_score = score
                best_move = key
    return best_move

print("Choose Difficulty:")
print("1 - Easy Clanker")
print("2 - Medium Clanker")
print("3 - Hard Clanker")
difficulty = input("Enter 1/2/3: ")

player_score = 0
clanker_score = 0
draw_score = 0


while True:
    board = create_board()
    current_turn = "x"

    while True:
        print_board(board)

        if current_turn == "x":
            move = input("Player X choose (a1-c3): ")
            if make_move(board, move, "x"):
                winner = check_winner(board)
                if winner:
                    print_board(board)
                    if winner == "Draw":
                        print("It's a Draw! Sayang oras!!")
                        draw_score += 1
                    else:
                        print(f"Player {winner.upper()} wins!")
                        player_score += 1
                    break
                current_turn = "o"
            else:
                print("Invalid move!")

        else:
            print("The Clanker is thinking...")

            if difficulty == "1":
                move = easy_clanker(board)
            elif difficulty == "2":
                move = medium_clanker(board)
            else:
                move = hard_clanker(board)

            print("Clanker chose:", move)
            make_move(board, move, "o")

            winner = check_winner(board)
            if winner:
                print_board(board)
                if winner == "Draw":
                    print("It's a draw sayang lang oras")
                    draw_score += 1
                else:
                    print(f"The Clanker won!!")
                    clanker_score += 1
                break
            current_turn = "x"

    print("\nScoreboard:")
    print("Player X:", player_score)
    print("Clanker O:", clanker_score)
    print("Draws:", draw_score)

    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break

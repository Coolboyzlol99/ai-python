import random
from colorama import Fore, Style, init
init(autoreset=True)

win_conditions = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def display_board(board):
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_win(board, symbol):
    for a, b, c in win_conditions:
        if board[a] == symbol and board[b] == symbol and board[c] == symbol:
            return True
    return False

def player_move(board, symbol):
    while True:
        move = input("Enter your move (1-9): ")

        if move.isdigit():
            move = int(move)

            if 1 <= move <= 9 and board[move - 1] not in ['X', 'O']:
                board[move - 1] = symbol
                break
        print("Invalid move. Try again.")

def ai_move(board, symbol):
    empty_positions = []

    for i in range(9):
        if board[i] not in ['X', 'O']:
            empty_positions.append(i)

    if empty_positions:
        move = random.choice(empty_positions)
        board[move] = symbol

def tic_tac_toe():
    print(Fore.CYAN + "Welcome to Tic Tac Toe!")
    
    name = input("Enter your name: ")
    
    if name == "":
        name = "Player"

    while True:

        board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

        player_symbol = input("Choose your symbol (X/O): ").upper()

        while player_symbol not in ['X', 'O']:
            player_symbol = input("Invalid choice. Choose your symbol (X/O): ").upper()

        if player_symbol == 'X':
            ai_symbol = 'O'
        else:
            ai_symbol = 'X'

        turn = "Player"

        while True:

            display_board(board)

            if turn == "Player":

                print(name + "'s turn")
                player_move(board, player_symbol)

                if check_win(board, player_symbol):
                    display_board(board)
                    print(Fore.GREEN + name + " wins!")
                    break

                turn = "AI"

            else:

                print("AI's turn")
                ai_move(board, ai_symbol)

                if check_win(board, ai_symbol):
                    display_board(board)
                    print(Fore.RED + "AI wins!")
                    break

                turn = "Player"

            if all(cell in ['X', 'O'] for cell in board):
                display_board(board)
                print(Fore.YELLOW + "It's a draw!")
                break

        again = input("Do you want to play again? (yes/no): ").lower()
        if again != "yes":
            print(Fore.CYAN + "Thanks for playing! Goodbye!")
            break

tic_tac_toe()
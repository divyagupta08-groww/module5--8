import random
from colorama import init, Fore, Style
init(autoreset=True)
# ======================================
# CONSTANTS (DO NOT EDIT)
# ======================================
win_conditions = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]

def display_board(board):
    """Prints the Tic-Tac-Toe board in color."""
    print()
    def colored(cell):
        if cell == 'X':
            return Fore.RED + cell + Style.RESET_ALL
        elif cell == 'O':
            return Fore.BLUE + cell + Style.RESET_ALL
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL

    print(' ' + colored(board[0]) + ' | ' + colored(board[1]) + ' | ' + colored(board[2]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + colored(board[3]) + ' | ' + colored(board[4]) + ' | ' + colored(board[5]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + colored(board[6]) + ' | ' + colored(board[7]) + ' | ' + colored(board[8]))
    print()

def player_choice():
    """Asks player to choose X or O and returns (player_symbol, ai_symbol)."""
    symbol = ''
    while symbol not in ['X', 'O']:
        symbol = input(Fore.GREEN + "Do you want to be X or O? " + Style.RESET_ALL).strip().upper()
    return ('X', 'O') if symbol == 'X' else ('O', 'X')

# ==========================================================
# TODO 1: player_move(board, symbol)
# ==========================================================
def player_move(board, symbol):
    # TODO: Ask for a move (1-9), validate empty spot, then place symbol
    move = -1
    while move not in range(1,10) or not board[move-1].isdigit():
        try:
            move = int(input("enter your move(1-9)"))
            if move not in range(1,10) or not board[move-1].isdigit():
                print("invalid move please try again")
        except ValueError:
            print("please enter a number from 1 to 9")
    board[move-1]=symbol

# ==========================================================
# TODO 2: ai_move(board, ai_symbol, player_symbol)
# ==========================================================
def ai_move(board, ai_symbol, player_symbol):
    # TODO A: Try to win in 1 move
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i]=ai_symbol
            if check_win(board_copy,ai_symbol):
                board[i]=ai_symbol
                return
    for i in range(9):
        if board[i].isdigit():
            board_copy = board.copy()
            board_copy[i]=player_symbol
            if check_win(board_copy,player_symbol):
                board[i]=player_symbol
                return

    # TODO B: Try to block player win in 1 move
    possible_moves = [i for i in range(9) if board[i].isdigit()]
    
    # TODO C: Else, pick a random empty spot
    move = random.choice(possible_moves)
    board[move]=ai_symbol
    pass

# ==========================================================
# TODO 3: check_win(board, symbol)
# ==========================================================
def check_win(board, symbol):
    # TODO: Loop through WIN_COMBOS and return True if symbol wins
    win_conditions = [ (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)]
    for condition in win_conditions:
        if board[condition[0]]==board[condition[1]]==board[condition[2]]==symbol:
            return True
    return False

# ============================================================
# TODO 4: check_full(board)
# ==========================================================
def check_full(board):
    # TODO: Return True if board has no digits left (all filled)
    return all(not spot.isdigit() for spot in board)
# ==========================================================
# MAIN GAME (NOW WITH A FEW TODOs)
# ==========================================================
def tic_tac_toe():
    print("Welcome to Tic-Tac-Toe!")

    # TODO (MAIN-1): Ask player's name in green and store it
    player_name = input(Fore.GREEN +"what is your name")
    # Hint: if empty, default to "Player"
    while True:
        board=["1","2","3","4","5","6","7","8","9"]
        player_symbol,ai_symbol = player_choice()
        turn = 'player'
        game_on = True
        while game_on:
            display_board(board)
            if turn=='player':
                player_move(board,player_symbol)
                if check_win(board,player_symbol):
                    display_board(board)
                    print("congratulations you won")
                    game_on = False
                else:
                    if check_full(board):
                        display_board(board)
                        print("its a draw")
                        break
                    else:
                        turn = 'AI'
            else:
                ai_move(board,ai_symbol,player_symbol)
                if check_win(board,ai_symbol):
                    display_board(board)
                    print("ai has won the game")
                    game_on = False
                else:
                    if check_full(board):
                                            display_board(board)
                                            print("its a draw")
                                            break
                    else:
                                            turn = 'player'
                            
if __name__ == "__main__":
    tic_tac_toe()
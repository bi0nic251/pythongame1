import random

def draw_board(board):
    """Draws the tic-tac-toe board using ASCII characters."""
    print(f" {board[7]} | {board[8]} | {board[9]} ")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]} ")
    print("---+---+---")
    print(f" {board[1]} | {board[2]} | {board[3]} ")

def is_winner(bo, le):
    """Checks if a player has won."""
    return ((bo[7] == le and bo[8] == le and bo[9] == le) or # Across the top
            (bo[4] == le and bo[5] == le and bo[6] == le) or # Across the middle
            (bo[1] == le and bo[2] == le and bo[3] == le) or # Across the bottom
            (bo[7] == le and bo[4] == le and bo[1] == le) or # Down the left
            (bo[8] == le and bo[5] == le and bo[2] == le) or # Down the middle
            (bo[9] == le and bo[6] == le and bo[3] == le) or # Down the right
            (bo[7] == le and bo[5] == le and bo[3] == le) or # Diagonal
            (bo[9] == le and bo[5] == le and bo[1] == le)) # Diagonal

def get_board_copy(board):
    """Makes a duplicate of the board list."""
    dupe_board = []
    for i in board:
        dupe_board.append(i)
    return dupe_board

def is_space_free(board, move):
    """Checks if a requested move is a free space."""
    return board[move] == ' '

def get_player_move(board):
    """Lets the player type in their move."""
    move = ' '
    while move not in '1 2 3 4 5 6 7 8 9'.split() or not is_space_free(board, int(move)):
        print('What is your next move? (1-9)')
        move = input()
    return int(move)

def choose_random_move_from_list(board, moves_list):
    """Picks a valid move from a provided list of moves."""
    possible_moves = []
    for move in moves_list:
        if is_space_free(board, move):
            possible_moves.append(move)
    if len(possible_moves) != 0:
        return random.choice(possible_moves)
    else:
        return None

def get_computer_move(board, computer_letter, player_letter):
    """
    Implements a simple AI strategy:
    1. Win if possible.
    2. Block the player from winning.
    3. Take a corner, center, or side in that order.
    """
    # Check if computer can win in next move
    for i in range(1, 10):
        board_copy = get_board_copy(board)
        if is_space_free(board_copy, i):
            board_copy[i] = computer_letter
            if is_winner(board_copy, computer_letter):
                return i
    
    # Check if player can win next and block them
    for i in range(1, 10):
        board_copy = get_board_copy(board)
        if is_space_free(board_copy, i):
            board_copy[i] = player_letter
            if is_winner(board_copy, player_letter):
                return i

    # Try to take the center (5), then a corner (1, 3, 7, 9), then a side (2, 4, 6, 8)
    move = choose_random_move_from_list(board, [1, 3, 7, 9])
    if move != None:
        return move
    if is_space_free(board, 5):
        return 5
    return choose_random_move_from_list(board, [2, 4, 6, 8])

def is_board_full(board):
    """Returns True if every space on the board has been taken."""
    for i in range(1, 10):
        if is_space_free(board, i):
            return False
    return True

# --- Main Game Loop ---
print('Welcome to Tic-Tac-Toe vs the Computer!')

while True:
    # Reset the board
    the_board = [' '] * 10
    player_letter = 'X'
    computer_letter = 'O'
    turn = 'player' # Player goes first
    print(f'The player will be {player_letter} and the computer will be {computer_letter}.')
    game_is_running = True

    while game_is_running:
        if turn == 'player':
            draw_board(the_board)
            move = get_player_move(the_board)
            the_board[move] = player_letter

            if is_winner(the_board, player_letter):
                draw_board(the_board)
                print('Hooray! You have won the game!')
                game_is_running = False
            elif is_board_full(the_board):
                draw_board(the_board)
                print('The game is a tie!')
                game_is_running = False
            else:
                turn = 'computer'
        else:
            move = get_computer_move(the_board, computer_letter, player_letter)
            the_board[move] = computer_letter

            if is_winner(the_board, computer_letter):
                draw_board(the_board)
                print('The computer has beaten you! You lose.')
                game_is_running = False
            elif is_board_full(the_board):
                draw_board(the_board)
                print('The game is a tie!')
                game_is_running = False
            else:
                turn = 'player'
    
    print('Do you want to play again? (yes or no)')
    if not input().lower().startswith('yes'):
        break

# Tic Tac Toe with Minimax AI

board = [' ' for _ in range(9)]

# Print board
def print_board():
    print()
    print(board[0], '|', board[1], '|', board[2])
    print('--+---+--')
    print(board[3], '|', board[4], '|', board[5])
    print('--+---+--')
    print(board[6], '|', board[7], '|', board[8])
    print()

# Check winner
def check_winner(player):
    win_conditions = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] == player:
            return True
    
    return False

# Check draw
def is_draw():
    return ' ' not in board

# Minimax algorithm
def minimax(is_maximizing):
    
    if check_winner('O'):
        return 1
    
    if check_winner('X'):
        return -1
    
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -1000
        
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False)
                board[i] = ' '
                best_score = max(best_score, score)
        
        return best_score
    
    else:
        best_score = 1000
        
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True)
                board[i] = ' '
                best_score = min(best_score, score)
        
        return best_score

# Computer best move
def best_move():
    
    best_score = -1000
    move = 0
    
    for i in range(9):
        if board[i] == ' ':
            
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            
            if score > best_score:
                best_score = score
                move = i
    
    board[move] = 'O'

# Player move
def player_move():
    
    move = int(input("Enter position (0-8): "))
    
    if board[move] == ' ':
        board[move] = 'X'
    else:
        print("Invalid move!")
        player_move()

# Main game loop
def play_game():
    
    print("TIC TAC TOE GAME")
    print("You are X | Computer is O")
    
    print_board()
    
    while True:
        
        # Player turn
        player_move()
        print_board()
        
        if check_winner('X'):
            print("🎉 You Win!")
            break
        
        if is_draw():
            print("🤝 Draw!")
            break
        
        # Computer turn
        print("Computer's Turn...")
        best_move()
        print_board()
        
        if check_winner('O'):
            print("💻 Computer Wins!")
            break
        
        if is_draw():
            print("🤝 Draw!")
            break


# Run game
play_game()

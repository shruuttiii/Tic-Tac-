import streamlit as st

# Initialize board
if "board" not in st.session_state:
    st.session_state.board = [" "]*9
    st.session_state.game_over = False

board = st.session_state.board

# Check winner
def check_winner(player):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(board[a]==board[b]==board[c]==player for a,b,c in win_conditions)

# Check draw
def is_draw():
    return " " not in board

# Minimax
def minimax(is_maximizing):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best = -1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best = max(score, best)
        return best
    else:
        best = 1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best = min(score, best)
        return best

# Computer move
def computer_move():
    best_score = -1000
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

# Player move
def player_move(i):
    if board[i] == " " and not st.session_state.game_over:
        board[i] = "X"

        if check_winner("X"):
            st.session_state.game_over = True
            st.success("🎉 You Win!")
            return

        if is_draw():
            st.session_state.game_over = True
            st.warning("🤝 Draw!")
            return

        computer_move()

        if check_winner("O"):
            st.session_state.game_over = True
            st.error("💻 Computer Wins!")
            return

        if is_draw():
            st.session_state.game_over = True
            st.warning("🤝 Draw!")

# UI
st.title("Tic Tac Toe AI 🤖")

cols = st.columns(3)

for i in range(9):
    with cols[i%3]:
        if st.button(board[i], key=i, use_container_width=True):
            player_move(i)

# Reset button
if st.button("Restart Game"):
    st.session_state.board = [" "]*9
    st.session_state.game_over = False

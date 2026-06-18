import math

def check_winner(board):
    """Checks all 8 possible winning combinations."""
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for pattern in win_patterns:
        a, b, c = pattern
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    
    if "" not in board:
        return "Tie"
    
    return None

def minimax(board, depth, is_maximizing):
    """
    The Minimax Algorithm. It simulates every possible future move.
    It assumes the AI is 'O' (maximizing) and the human is 'X' (minimizing).
    """
    result = check_winner(board)
    if result == "O": return 10 - depth # AI wins (faster is better)
    if result == "X": return depth - 10 # Human wins (bad for AI)
    if result == "Tie": return 0        # Draw

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = ""
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                score = minimax(board, depth + 1, True)
                board[i] = ""
                best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    """Calculates the absolute best move for the AI to make."""
    best_score = -math.inf
    best_move = -1
    
    # Check all empty spots and simulate the game from there
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = ""
            if score > best_score:
                best_score = score
                best_move = i
                
    return best_move
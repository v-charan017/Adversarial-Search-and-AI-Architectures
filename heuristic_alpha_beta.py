import json

def check_terminal(board):
    win_paths = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    for a, b, c in win_paths:
        if board[a] == board[b] == board[c] and board[a] != ' ': return board[a]
    if ' ' not in board:
        return 'Draw'
    return None

def heuristic_eval(board):
    score = 0
    if board[4] == 'X': score += 2
    elif board[4] == 'O': score -= 2
    return score

def heuristic_alphabeta(board, depth, alpha, beta, is_maximizing, max_depth):
    result = check_terminal(board)
    if result == 'X':
        return 100
    if result == 'O':
        return -100
    if result == 'Draw':
        return 0
    if depth == max_depth: return heuristic_eval(board)

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = heuristic_alphabeta(board, depth + 1, alpha, beta, False, max_depth)
                board[i] = ' '
                best_score = max(score, best_score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = heuristic_alphabeta(board, depth + 1, alpha, beta, True, max_depth)
                board[i] = ' '
                best_score = min(score, best_score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
        return best_score

def find_best_move(board, max_depth=2):
    best_score = -float('inf')
    best_move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = heuristic_alphabeta(board, 0, -float('inf'), float('inf'), False, max_depth)
            board[i] = ' '
            if score > best_score:
                best_score, best_move = score, i
    return best_move

def print_board(board):
    for i in range(9):
        if board[i] == ' ':
            print(f"{i}", end=" ")
        else:
            print(board[i], end=" ")
        if (i+1)%3 == 0:
            print()

def load_test_cases(filepath="boards.json"):
    with open(filepath, 'r') as file:
        return json.load(file)

if __name__ == "__main__":

    test_cases = load_test_cases("boards.json")
    for test_name, test_data in test_cases.items():
        board = test_data["board"]
        
        print(f"{test_name}:")
        print_board(board)
        
        best_move = find_best_move(board, max_depth=2)
        print(f"Heuristic Alpha-Beta chose move: {best_move}\n")
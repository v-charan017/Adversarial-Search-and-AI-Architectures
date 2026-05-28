import math
import random
import copy
import json

class State:
    def __init__(self, board=None, player='X'):
        self.board = board if board else [' ']*9
        self.player = player

    def get_legal_moves(self):
        return [i for i, x in enumerate(self.board) if x == ' ']

    def move(self, index):
        new_state = State(list(self.board), 'O' if self.player == 'X' else 'X')
        new_state.board[index] = self.player
        return new_state

    def check_result(self):
        win_paths = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
        for a, b, c in win_paths:
            if self.board[a] == self.board[b] == self.board[c] != ' ':
                return self.board[a]
        if ' ' not in self.board:
            return 'Draw'
        return None

class Node:
    def __init__(self, state, parent=None, move=None):
        self.state = state
        self.parent = parent
        self.move = move
        self.children = []
        self.wins = 0
        self.visits = 0
        self.untried_moves = state.get_legal_moves()

def mcts(root_state, iterations=1000):
    root_node = Node(root_state)

    for _ in range(iterations):
        node = root_node
        state = copy.deepcopy(root_state)

        while not node.untried_moves and node.children:
            node = max(node.children, key=lambda c: (c.wins / c.visits) + 
                       1.41 * math.sqrt(math.log(node.visits) / c.visits))
            state = state.move(node.move)

        if node.untried_moves:
            m = random.choice(node.untried_moves)
            state = state.move(m)
            child_node = Node(state, parent=node, move=m)
            node.untried_moves.remove(m)
            node.children.append(child_node)
            node = child_node

        while state.check_result() is None:
            state = state.move(random.choice(state.get_legal_moves()))

        result = state.check_result()
        while node is not None:
            node.visits += 1
            if result == node.parent.state.player if node.parent else False:
                node.wins += 1
            elif result == 'Draw':
                node.wins += 0.5
            node = node.parent

    return max(root_node.children, key=lambda c: c.visits).move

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
        initial_state = State(board, 'X')
        best_move = mcts(initial_state, iterations=2000)
        print(f"Monte Carlo chose move: {best_move}\n")
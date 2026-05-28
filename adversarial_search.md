# Adversarial Search Algorithms
This project implements four different adversarial search algorithms. All implementations use Tic-Tac-Toe as the base game environment to compute the best possible move for the AI (Player 'X').

The board configurations for testing are loaded dynamically from a JSON file, treating the problem as a Data-Driven Task.

---

## Minimax Search
The [Code](minimax.py)  
Minimax is an adversarial search algorithm that explores the entire game tree to the very end. It assumes that both players are playing optimally to win.

Main Logic:  
It builds an exhaustive search tree, that is:
- Recursively evaluates every possible move until a terminal state (Win, Lose, Draw) is reached.
- The "Maximizing" player (X) tries to get the highest score (+1).
- The "Minimizing" player (O) tries to get the lowest score (-1).
- Returns the computed best move by bubbling the scores back up the tree.

Sample Output:  
<img src="screenshots/minimax.png" alt="Australia Output" width="200" />

---

## Alpha-Beta Pruning
The [Code](alpha_beta_pruning.py)  
This is a mathematical optimization of the standard Minimax algorithm. It yields the exact same results as Minimax but runs significantly faster by skipping (pruning) branches of the game tree that cannot possibly affect the final decision.

Main Logic:  
Passes two variables down the recursion tree: `alpha` and `beta`.
- `alpha` represents the best guaranteed score for the Maximizer.
- `beta` represents the best guaranteed score for the Minimizer.
- If at any point `beta <= alpha`, the algorithm stops evaluating that branch (prunes it) because the opponent will never allow that path to be reached.

Sample Output:  
<img src="screenshots/alpha-beta.png" alt="Australia Output" width="200" />

---

## Heuristic Alpha-Beta Search
The [Code](heuristic_alpha_beta.py)  
Standard Alpha-Beta is still too slow for complex games because it searches all the way to a terminal state. This implementation introduces a depth limit to stop the search early and evaluate the board using heuristics.

Main Logic:  
- The search stops when it reaches the specified `max_depth` limit (e.g., depth 2).
- Instead of checking for a terminal win/loss, it calls `heuristic_eval()` to guess the board state.
- The heuristic assigns a numerical score based on board advantages (e.g., controlling the center tile gives +2 points).

Sample Output:  
<img src="screenshots/heuristic-alpha-beta.png" alt="Australia Output" width="200" />

---

## Monte-Carlo Tree Search (MCTS)
The [Code](monte_carlo_tree_search.py)  
Unlike Minimax, MCTS does not use exhaustive evaluation. Instead, it relies on randomized simulations (playouts) to incrementally build a search tree and find the most promising moves. It is highly effective in modern engines.

Main Logic:  
The algorithm runs in a loop for a set number of iterations (e.g., 2000), executing four continuous phases:
- Selection: Traverses the tree from the root using the Upper Confidence Bound (UCT) formula to mathematically balance exploration of new moves and exploitation of known good moves.
- Expansion: Adds a new child node to the tree for an untried legal move.
- Simulation: Plays entirely random moves from the new node until the game ends.
- Backpropagation: Updates the win/loss and visit stats for all nodes visited during the selection phase based on the simulation result.

Sample Output:  
<img src="screenshots/monte-carlo.png" alt="Australia Output" width="200" />

---

# Test Cases and Configuration
The [Configuration](boards.json)  
To ensure correctness, all four algorithms are tested on the exact same board configurations.

Main Logic:
- The board states are stored in a dictionary format inside `boards.json`.
- The dataset contains 20 distinct scenarios (e.g., forced blocks, immediate wins, early-game openings).
- The Python scripts iterate through these configurations, print the board layout, and output the computed best move.
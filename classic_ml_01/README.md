# Module 1 - Game Theory: 8-puzzle solver

Solves the 3x3 sliding puzzle. `0` is the empty cell and the goal is:

```
1 2 3
4 5 6
7 8 0
```

## Files

| File | Exercise | Algorithm | Result |
|---|---|---|---|
| `puzzle_solver.py` | ex00 | Breadth-First Search (BFS) | First solution found (also the shortest) |
| `puzzle_solver_ad.py` | ex01 | Depth-First Search with pruning | Improving paths, then the shortest |

## Usage

The terminal version needs only Python 3.

```bash
python3 puzzle_solver.py                      # random puzzle
python3 puzzle_solver.py 1 2 3 4 0 6 7 5 8    # chosen state
python3 puzzle_solver_ad.py 1 2 3 4 0 6 7 5 8
```

Optional web interface:

```bash
python3 -m venv ~/venv
source ~/venv/bin/activate
pip install streamlit
streamlit run puzzle_solver.py
```

## General workflow

```
Start
  |
  v
State given on command line? --no--> generate a random state
  | yes                                   |
  v                                       |
Valid (0 to 8, once each)? --no--> print error, exit
  | yes                                   |
  v                                       v
Print initial state  <---------------------
  |
  v
Inversion count even? --no--> "Puzzle is unsolvable!"
  | yes
  v
Search (BFS or DFS)
  |
  v
Print the steps
```

## ex00 workflow: BFS

```
Put the start state in a queue
  |
  v
Take the oldest state  <------------------+
  |                                       |
  v                                       |
Is it the goal? --no--> add its unseen neighbours
  | yes
  v
Follow the parents back to the start, then reverse
```

## ex01 workflow: DFS with pruning

```
search(state, depth)
  |
  v
depth + Manhattan distance >= best length? --yes--> go back
  | no
  v
State already reached at this depth or less? --yes--> go back
  | no
  v
Goal? --yes--> save as best, print "Solving in N moves", go back
  | no
  v
search(each neighbour, depth + 1)
```

When every branch has been explored or cut, the saved path is the shortest.
The program prints each improvement, not every possible path.

## Main functions

| Function | Role |
|---|---|
| `parse_state` | Reads and validates the input |
| `random_state` | Creates a random board |
| `is_solvable` | Checks that the inversion count is even |
| `neighbors` | Lists the states one move away |
| `solve` | Runs the search |
| `distance` | Manhattan distance (ex01 only) |
| `format_board` | Turns a state into three lines |
| `run_cli`, `run_ui` | Terminal and Streamlit interfaces |

## Test cases

| State | Expected |
|---|---|
| `1 2 3 4 5 6 7 8 0` | 0 moves |
| `1 2 3 4 0 6 7 5 8` | 2 moves |
| `1 2 3 4 5 6 8 7 0` | Unsolvable |
| `8 6 7 2 5 4 3 0 1` | 31 moves |

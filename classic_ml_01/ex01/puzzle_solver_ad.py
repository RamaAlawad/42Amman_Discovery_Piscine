"""8-puzzle solver: finds better and better paths until the shortest.

Terminal:  python3 puzzle_solver_ad.py [1 2 3 4 0 6 7 5 8]
Browser:   streamlit run puzzle_solver_ad.py
"""
import random
import sys

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MAX_MOVES = 31  # no solvable 3x3 puzzle needs more


def parse_state(text):
    try:
        state = tuple(int(x) for x in text.replace(",", " ").split())
    except ValueError:
        raise ValueError("Use numbers only (0 is the empty cell).")
    if sorted(state) != list(range(9)):
        raise ValueError("Enter each number from 0 to 8 exactly once.")
    return state


def random_state():
    return tuple(random.sample(range(9), 9))


def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(8) for j in range(i + 1, 8)
                     if tiles[i] > tiles[j])
    return inversions % 2 == 0


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            cells = list(state)
            target = r * 3 + c
            cells[blank], cells[target] = cells[target], cells[blank]
            yield tuple(cells)


def distance(state):
    """Manhattan distance: the fewest moves that could still be needed."""
    total = 0
    for index, tile in enumerate(state):
        if tile:
            goal = tile - 1
            total += abs(index // 3 - goal // 3) + abs(index % 3 - goal % 3)
    return total


def solve(start, on_found):
    """Depth-first search with pruning (branch and bound).

    Calls on_found(moves) for every shorter path, returns the shortest.
    """
    best = None
    best_length = MAX_MOVES + 1
    depth_seen = {}  # state -> fewest moves used to reach it
    path = []

    def search(state, depth):
        nonlocal best, best_length
        # Cut branches that cannot beat the best path.
        if depth + distance(state) >= best_length:
            return
        # Cut states already reached by a path at least as short.
        if depth >= depth_seen.get(state, MAX_MOVES + 1):
            return
        depth_seen[state] = depth
        if state == GOAL:
            best, best_length = path.copy(), depth
            on_found(depth)
            return
        for nxt in neighbors(state):
            path.append(nxt)
            search(nxt, depth + 1)
            path.pop()

    search(start, 0)
    return best


def format_board(state):
    return "\n".join(" ".join(map(str, state[i:i + 3])) for i in (0, 3, 6))


def format_steps(path):
    return "\n".join(f"Step {n}:\n{format_board(s)}"
                     for n, s in enumerate(path, 1))


def run_cli(args):
    try:
        start = parse_state(" ".join(args)) if args else random_state()
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)

    print("Initial state of the puzzle:")
    print(format_board(start))
    print("Solving the puzzle...")
    if not is_solvable(start):
        print("Puzzle is unsolvable!")
        return
    path = solve(start, lambda moves: print(f"Solving in {moves} moves"))
    print(f"Shortest path found: {len(path)} moves")
    if path:
        print(format_steps(path))


def run_ui():
    import streamlit as st

    st.title("8-puzzle: shortest path")
    if "start" not in st.session_state:
        st.session_state.start = random_state()
    if st.button("New random puzzle"):
        st.session_state.start = random_state()
    text = st.text_input("Or enter a state (0 is the empty cell)",
                         placeholder="1 2 3 4 0 6 7 5 8")
    if st.button("Use this state"):
        try:
            st.session_state.start = parse_state(text)
        except ValueError as error:
            st.error(str(error))

    start = st.session_state.start
    st.subheader("Initial state")
    st.code(format_board(start), language=None)
    if not is_solvable(start):
        st.error("Puzzle is unsolvable!")
        return
    found = []
    with st.spinner("Solving the puzzle..."):
        path = solve(start, found.append)
    for moves in found:
        st.write(f"Solving in {moves} moves")
    st.success(f"Shortest path found: {len(path)} moves")
    if path:
        st.code(format_steps(path), language=None)


def inside_streamlit():
    try:
        from streamlit.runtime import exists
    except ImportError:
        return False
    return exists()


if __name__ == "__main__":
    if inside_streamlit():
        run_ui()
    else:
        run_cli(sys.argv[1:])
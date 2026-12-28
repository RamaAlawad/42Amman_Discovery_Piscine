"""8-puzzle solver.

Terminal:  python3 puzzle_solver.py [1 2 3 4 0 6 7 5 8]
Browser:   streamlit run puzzle_solver.py

A state is a tuple of nine tiles.  Zero represents the empty cell, and
neighbors are produced by swapping zero with a tile directly above, below,
left, or right of it.
"""
import random
import sys
from collections import deque

# The tuple (1, 2, 3, 4, 5, 6, 7, 8, 0) is the final position.
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# ---------- logic (shared by both interfaces) ----------

def parse_state(text):
    """Turn input such as '1 2 3 4 0 6 7 5 8' into a board tuple.

    Commas are accepted as separators too.  The validation prevents invalid
    tiles or duplicate tiles from reaching the solver.
    """
    try:
        # Replacing commas makes both whitespace- and comma-separated input work.
        state = tuple(int(x) for x in text.replace(",", " ").split())
    except ValueError:
        raise ValueError("Use numbers only (0 is the empty cell).")

    # Exactly one copy of every number from 0 through 8 is required.
    if sorted(state) != list(range(9)):
        raise ValueError("Enter each number from 0 to 8 exactly once.")
    return state


def random_state():
    """Return a random permutation of the nine puzzle tiles.

    Random permutations can be unsolvable, so the solver checks this before
    searching for a solution.
    """
    return tuple(random.sample(range(9), 9))


def is_solvable(state):
    """Check whether the board can reach the goal on a 3x3 grid.

    Remove zero, then count pairs whose values occur in reverse order.  If
    the count is even, the puzzle is solvable for an odd-width board.
    """
    tiles = [tile for tile in state if tile != 0]
    inversions = sum(
        1
        for i in range(len(tiles))
        for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )
    return inversions % 2 == 0


def neighbors(state):
    """Yield every board that can be formed by one valid move."""
    blank = state.index(0)

    # divmod converts the flat board index into a row and column.
    row, col = divmod(blank, 3)

    # The four offsets represent up, down, left, and right moves.
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc

        # Skip an offset when it would fall outside the 3x3 board.
        if 0 <= r < 3 and 0 <= c < 3:
            cells = list(state)
            target = r * 3 + c

            # Swapping zero with the target tile performs the puzzle move.
            cells[blank], cells[target] = cells[target], cells[blank]
            yield tuple(cells)


def solve(start):
    """Find the shortest sequence of moves from start to GOAL with BFS.

    Breadth-first search explores all states at one distance before any state
    at the next distance, so the first goal found is reached by a shortest
    path.  parent maps each visited state to the state that discovered it.
    """
    if not is_solvable(start):
        return None

    # parent both records the route and identifies states that were visited.
    parent = {start: None}
    queue = deque([start])

    while queue:
        state = queue.popleft()

        if state == GOAL:
            # Walk backward through parent links to rebuild the solution.
            path = []
            while parent[state] is not None:
                path.append(state)
                state = parent[state]
            return path[::-1]

        for nxt in neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)

    # This is only reached if a solvable puzzle is not connected to the goal.
    return None


def format_board(state):
    """Convert a flat state tuple into readable three-row board text."""
    return "\n".join(
        " ".join(map(str, state[i:i + 3]))
        for i in (0, 3, 6)
    )


# ---------- command line ----------

def run_cli(args):
    """Run the puzzle solver as a terminal application."""
    try:
        # Use command-line arguments as a state, or create a random one.
        start = parse_state(" ".join(args)) if args else random_state()
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)

    print("Initial state of the puzzle:")
    print(format_board(start))
    print("Solving the puzzle...")

    path = solve(start)
    if path is None:
        print("Puzzle is unsolvable!")
        return

    print(f"Solution found in {len(path)} steps.")
    for number, state in enumerate(path, 1):
        print(f"Step {number}:")
        print(format_board(state))


# ---------- Streamlit ----------

def board_html(state):
    """Create a styled 3x3 HTML grid for display in Streamlit."""
    cells = ""
    for tile in state:
        # Dashed styling identifies the empty cell; other tiles are solid.
        style = (
            "border:2px dashed #8a94a6;" if tile == 0
            else "background:#1f6f78;color:#fff;"
        )
        cells += (
            f'<div style="{style}aspect-ratio:1;display:flex;'
            'align-items:center;justify-content:center;border-radius:8px;'
            f'font-size:2.2rem;font-weight:700">{tile or ""}</div>'
        )

    return (
        '<div style="display:grid;grid-template-columns:repeat(3,1fr);'
        f'gap:8px;max-width:270px;margin:0 0 1rem">{cells}</div>'
    )


def run_ui():
    """Run the interactive puzzle interface in Streamlit."""
    import streamlit as st

    st.title("8-puzzle solver")

    # Session state keeps the chosen puzzle while Streamlit redraws the page.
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
    st.markdown(board_html(start), unsafe_allow_html=True)

    path = solve(start)
    if path is None:
        st.error("Puzzle is unsolvable!")
        return
    st.success(f"Solution found in {len(path)} steps.")

    # A solved board has an empty path, so there is no move to display.
    if not path:
        return

    # states[0] is the start; states[n] is the board after n moves.
    states = [start] + path

    # Include the puzzle tuple in the key so changing puzzles resets the slider.
    step = st.slider("Step", 0, len(path), 0, key=f"step-{start}")
    st.markdown(board_html(states[step]), unsafe_allow_html=True)

    with st.expander("Show all steps"):
        st.code("\n\n".join(
            f"Step {n}:\n{format_board(s)}" for n, s in enumerate(path, 1)
        ), language=None)


def inside_streamlit():
    """Return True when the script is running inside a Streamlit session."""
    try:
        from streamlit.runtime import exists
    except ImportError:
        return False

    # This distinguishes Streamlit execution from direct terminal execution.
    return exists()


if __name__ == "__main__":
    # Select the interface automatically based on how the script is launched.
    if inside_streamlit():
        run_ui()
    else:
        run_cli(sys.argv[1:])
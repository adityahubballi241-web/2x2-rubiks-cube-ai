
import streamlit as st
import cube_solver as cs

st.set_page_config(
    page_title="2x2 Rubik's Cube AI",
    page_icon="🧩",
    layout="wide"
)

# Session state
if "cube" not in st.session_state:
    st.session_state.cube = cs.SOLVED

if "scramble" not in st.session_state:
    st.session_state.scramble = []

if "result" not in st.session_state:
    st.session_state.result = None

st.title("🧩 2x2 Rubik's Cube AI Solver")

st.markdown(
    "An Artificial Intelligence project using "
    "heuristic search algorithms."
)

st.divider()

# Algorithm selection
algorithm = st.selectbox(
    "Select AI Search Algorithm",
    ["A*", "GBFS"]
)

st.caption(
    "A* uses path cost and heuristic value. "
    "GBFS prioritizes the heuristic value."
)

# Display cube
st.subheader("Current Cube")

COLOR_EMOJI = {
    "W": "⬜",
    "Y": "🟨",
    "G": "🟩",
    "B": "🟦",
    "R": "🟥",
    "O": "🟧"
}

for face in cs.FACES:
    start = list(cs.FACES).index(face) * 4
    stickers = cs.SOLVED[start:start+4]
    current = st.session_state.cube[start:start+4]

    symbols = " ".join(
        COLOR_EMOJI[c] for c in current
    )

    st.write(f"**{face} face:** {symbols}")

st.write(
    "Heuristic value:",
    cs.heuristic(st.session_state.cube)
)

st.divider()

# Controls
col1, col2 = st.columns(2)

with col1:
    if st.button("🔀 Scramble Cube", use_container_width=True):

        cube, sequence = cs.scramble_cube(5)

        st.session_state.cube = cube
        st.session_state.scramble = sequence
        st.session_state.result = None

        st.rerun()

with col2:
    if st.button("🤖 Solve Cube", use_container_width=True):

        with st.spinner("AI is searching for a solution..."):

            result = cs.solve(
                st.session_state.cube,
                algorithm=algorithm,
                max_nodes=50000
            )

        st.session_state.result = result

# Scramble information
if st.session_state.scramble:
    st.write(
        "**Scramble sequence:**",
        " ".join(st.session_state.scramble)
    )

# Results
if st.session_state.result is not None:

    result = st.session_state.result

    st.divider()
    st.subheader("AI Solver Results")

    st.metric("Explored Nodes", result["explored"])

    st.metric(
        "Execution Time",
        f'{result["time"]:.6f} seconds'
    )

    if result["solved"]:

        st.success("Solution found!")

        st.write(
            "**Solution moves:**",
            " ".join(result["solution"]) or "Already solved"
        )

        st.metric(
            "Solution Length",
            len(result["solution"])
        )

        # Apply the solution and verify
        if st.button("Apply Solution"):

            final_state = st.session_state.cube

            for move in result["solution"]:
                final_state = cs.apply_move(final_state, move)

            if final_state == cs.SOLVED:
                st.session_state.cube = final_state
                st.success("Cube successfully solved!")
                st.rerun()
            else:
                st.error("Solution verification failed.")

    else:
        st.warning(
            "No solution found within the search limit. "
            "Try a shorter scramble."
        )

st.divider()

st.subheader("About This AI Project")

st.write("""
This project demonstrates heuristic search techniques
for solving a 2x2 Rubik's Cube.

Algorithms:
- Greedy Best-First Search (GBFS)
- A* Search

Performance measurements:
- Explored nodes
- Execution time
- Solution length
""")

st.caption("Developed as an Artificial Intelligence academic project.")

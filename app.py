
import streamlit as st
import cube_solver as cs

st.set_page_config(
    page_title="2x2 Rubik's Cube AI",
    page_icon="🧩",
    layout="wide"
)

# Initialize session state
defaults = {
    "cube": cs.SOLVED,
    "start_cube": cs.SOLVED,
    "scramble": [],
    "result": None,
    "step": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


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
    "GBFS prioritizes heuristic value."
)

# Cube display
st.subheader("Current Cube")

COLOR_EMOJI = {
    "W": "⬜",
    "Y": "🟨",
    "G": "🟩",
    "B": "🟦",
    "R": "🟥",
    "O": "🟧"
}

for index, face in enumerate(cs.FACES):

    start = index * 4
    current = st.session_state.cube[start:start + 4]

    symbols = " ".join(
        COLOR_EMOJI[c] for c in current
    )

    st.write(f"**{face} face:** {symbols}")


st.metric(
    "Heuristic Value",
    cs.heuristic(st.session_state.cube)
)

st.divider()

# Scramble and solve controls
col1, col2 = st.columns(2)

with col1:
    if st.button("🔀 Scramble Cube", use_container_width=True):

        cube, sequence = cs.scramble_cube(5)

        st.session_state.cube = cube
        st.session_state.start_cube = cube
        st.session_state.scramble = sequence
        st.session_state.result = None
        st.session_state.step = 0

        st.rerun()

with col2:
    if st.button("🤖 Solve Cube", use_container_width=True):

        with st.spinner("AI is finding a solution..."):

            result = cs.solve(
                st.session_state.cube,
                algorithm=algorithm,
                max_nodes=50000
            )

        st.session_state.result = result
        st.session_state.start_cube = st.session_state.cube
        st.session_state.step = 0

        st.rerun()


# Display scramble
if st.session_state.scramble:
    st.write(
        "**Scramble sequence:**",
        " ".join(st.session_state.scramble)
    )


# Display AI results
if st.session_state.result is not None:

    result = st.session_state.result

    st.divider()
    st.subheader("AI Solver Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Explored Nodes", result["explored"])
    col2.metric("Execution Time", f'{result["time"]:.6f} s')

    if result["solved"]:

        solution = result["solution"]

        col3.metric("Solution Length", len(solution))

        st.success("AI solution found!")

        st.write(
            "**Solution moves:**",
            " ".join(solution) if solution else "Already solved"
        )

        st.write(
            f"**Progress:** {st.session_state.step} / {len(solution)} moves"
        )

        if len(solution) > 0:

            progress = st.session_state.step / len(solution)

            st.progress(progress)

        # Step-by-step controls
        st.subheader("Watch AI Solve the Cube")

        next_col, reset_col = st.columns(2)

        with next_col:

            if st.button(
                "➡️ Next Move",
                disabled=st.session_state.step >= len(solution),
                use_container_width=True
            ):

                move = solution[st.session_state.step]

                st.session_state.cube = cs.apply_move(
                    st.session_state.cube,
                    move
                )

                st.session_state.step += 1

                st.rerun()

        with reset_col:

            if st.button(
                "🔄 Reset Steps",
                use_container_width=True
            ):

                st.session_state.cube = st.session_state.start_cube
                st.session_state.step = 0

                st.rerun()

        if st.session_state.step == len(solution):

            if st.session_state.cube == cs.SOLVED:
                st.success("🎉 Congratulations! Cube solved successfully!")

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

The application also demonstrates step-by-step solution playback.
""")

st.caption("Artificial Intelligence Academic Project")

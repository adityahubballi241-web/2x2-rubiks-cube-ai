# 2×2 Rubik's Cube Solver Using Heuristic Search Algorithms

An Artificial Intelligence academic project that explores heuristic search techniques for solving a 2×2 Rubik's Cube.

## Live Demo

**Website:** https://rubiks-cube-ai.streamlit.app

## Project Overview

This project implements heuristic search algorithms to find a solution for a scrambled 2×2 Rubik's Cube.

It demonstrates how Artificial Intelligence can use heuristic functions to guide the search towards a goal state.

## Algorithms Implemented

- Greedy Best-First Search (GBFS)
- A* Search

## Heuristic Design

The project uses two estimates:

1. Mismatched sticker count.
2. Unsolved corner position count.

The improved heuristic combines these estimates using their maximum.

\[
h(n)=\max(h_1(n),h_2(n))
\]

## Features

- Generate random cube scrambles.
- Select between A* and GBFS.
- Calculate a solution sequence.
- Apply solution moves step by step.
- Display explored nodes and execution time.
- Display solution length and heuristic value.

## Technology Stack

- Python
- Streamlit
- Google Colab
- GitHub

## Project Structure

```text
2x2-rubiks-cube-ai/
│
├── app.py
├── cube_solver.py
├── requirements.txt
└── README.md
```

## Performance Evaluation

The algorithms are evaluated using:

- Number of explored nodes.
- Execution time.
- Solution length.

Actual experimental results should be recorded from the application.

## How to Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Future Enhancements

- Interactive 3D Rubik's Cube visualization.
- Stronger heuristic functions.
- Iterative Deepening A* (IDA*).
- Larger scramble testing and performance analysis.

## Author

**Aditya Hubballi**

Artificial Intelligence Academic Project

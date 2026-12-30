
import math
import random
import heapq
import time
from itertools import product, count

# Six cube faces
FACES = {
    'U': (0, 1, 0),
    'D': (0, -1, 0),
    'F': (0, 0, 1),
    'B': (0, 0, -1),
    'R': (1, 0, 0),
    'L': (-1, 0, 0)
}

COLORS = {
    'U': 'W', 'D': 'Y', 'F': 'G',
    'B': 'B', 'R': 'R', 'L': 'O'
}

# Create sticker positions
STICKERS = []

for face, normal in FACES.items():
    axis = next(i for i, x in enumerate(normal) if x != 0)

    for coords in product([-1, 1], repeat=2):
        pos = [0, 0, 0]
        pos[axis] = normal[axis]

        other_axes = [i for i in range(3) if i != axis]

        for i, value in zip(other_axes, coords):
            pos[i] = value

        STICKERS.append((tuple(pos), normal))

INDEX = {key: i for i, key in enumerate(STICKERS)}

SOLVED = tuple(
    COLORS[face]
    for face in FACES
    for _ in range(4)
)

MOVES = [
    "U", "U'", "D", "D'",
    "L", "L'", "R", "R'",
    "F", "F'", "B", "B'"
]


def rotate_vector(v, axis):
    dot = sum(a * b for a, b in zip(axis, v))

    cross = (
        axis[1]*v[2] - axis[2]*v[1],
        axis[2]*v[0] - axis[0]*v[2],
        axis[0]*v[1] - axis[1]*v[0]
    )

    return tuple(
        dot*axis[i] - cross[i]
        for i in range(3)
    )


MOVE_PERMS = {}

for face, axis in FACES.items():
    perm = list(range(24))

    for source, (pos, normal) in enumerate(STICKERS):
        if sum(a*b for a, b in zip(pos, axis)) == 1:
            new_pos = rotate_vector(pos, axis)
            new_normal = rotate_vector(normal, axis)
            destination = INDEX[(new_pos, new_normal)]
            perm[source] = destination

    MOVE_PERMS[face] = perm


def apply_quarter_turn(state, face):
    new_state = [''] * 24

    for source, destination in enumerate(MOVE_PERMS[face]):
        new_state[destination] = state[source]

    return tuple(new_state)


def apply_move(state, move):
    face = move[0]
    turns = 3 if move.endswith("'") else 1

    for _ in range(turns):
        state = apply_quarter_turn(state, face)

    return state


def scramble_cube(number_of_moves=5):
    state = SOLVED
    sequence = []
    previous_face = None

    for _ in range(number_of_moves):
        choices = [
            m for m in MOVES
            if m[0] != previous_face
        ]

        move = random.choice(choices)
        state = apply_move(state, move)
        sequence.append(move)
        previous_face = move[0]

    return state, sequence


# Corner groups
corner_groups = {}

for i, (position, normal) in enumerate(STICKERS):
    corner_groups.setdefault(position, []).append(i)

CORNER_GROUPS = list(corner_groups.values())


def heuristic(state):
    mismatched = sum(
        state[i] != SOLVED[i]
        for i in range(24)
    )

    h1 = math.ceil(mismatched / 12)

    unsolved = sum(
        any(state[i] != SOLVED[i] for i in group)
        for group in CORNER_GROUPS
    )

    h2 = math.ceil(unsolved / 4)

    return max(h1, h2)


def solve(start_state, algorithm="A*", max_nodes=50000):

    start_time = time.perf_counter()
    tie = count()

    queue = [
        (heuristic(start_state), 0, next(tie), start_state)
    ]

    best_g = {start_state: 0}
    parent = {start_state: (None, None)}
    explored = 0

    while queue and explored < max_nodes:

        priority, g, _, state = heapq.heappop(queue)

        if algorithm == "A*" and g != best_g.get(state):
            continue

        explored += 1

        if state == SOLVED:
            path = []
            current = state

            while parent[current][0] is not None:
                previous, move = parent[current]
                path.append(move)
                current = previous

            path.reverse()

            return {
                "solution": path,
                "explored": explored,
                "time": time.perf_counter() - start_time,
                "solved": True
            }

        for move in MOVES:

            next_state = apply_move(state, move)
            new_g = g + 1

            if algorithm == "A*":
                if new_g >= best_g.get(next_state, float("inf")):
                    continue

                best_g[next_state] = new_g
                parent[next_state] = (state, move)
                score = new_g + heuristic(next_state)

            else:
                if next_state in parent:
                    continue

                parent[next_state] = (state, move)
                score = heuristic(next_state)

            heapq.heappush(
                queue,
                (score, new_g, next(tie), next_state)
            )

    return {
        "solution": None,
        "explored": explored,
        "time": time.perf_counter() - start_time,
        "solved": False
    }

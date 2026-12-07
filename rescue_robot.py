
"""
ACI Assignment 1 - PS03: Rescue Robot

Algorithm: Greedy Best-First Search (GBFS)
Heuristic 1: Manhattan Distance
Heuristic 2: Risk-Aware Heuristic
"""

import argparse
import heapq
from itertools import count
from pathlib import Path


# ==========================================================
# 1. CONSTANTS
# ==========================================================

SIZE = 8
ALPHA = 2

DIRECTIONS = (
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
)


# ==========================================================
# 2. INPUT READING AND VALIDATION
# ==========================================================

def read_input(filename):
    """Read and validate the warehouse grid."""

    content = Path(filename).read_text(encoding="utf-8-sig")

    grid = [
        list("".join(line.split()))
        for line in content.splitlines()
        if line.strip()
    ]

    # Validate grid dimensions
    if len(grid) != SIZE or any(
        len(row) != SIZE for row in grid
    ):
        raise ValueError("Expected an 8 x 8 grid.")

    # Validate cell symbols
    if any(
        cell not in "SFH#."
        for row in grid
        for cell in row
    ):
        raise ValueError(
            "Invalid cell symbol. Use S, F, H, # or ."
        )

    starts = []
    fires = []

    # Identify start and fire locations
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):

            if cell == "S":
                starts.append((r, c))

            elif cell == "F":
                fires.append((r, c))

    # Validate starting position
    if starts != [(0, 0)]:
        raise ValueError(
            "Expected exactly one S at (0,0)."
        )

    # Validate number of fire hotspots
    if len(fires) != 3:
        raise ValueError(
            "Expected exactly three fire hotspots."
        )

    return grid, starts[0], fires


# ==========================================================
# 3. NEIGHBOR GENERATION
# ==========================================================

def adjacent(node):
    """Generate in-bounds orthogonal neighboring cells."""

    for dr, dc in DIRECTIONS:

        r = node[0] + dr
        c = node[1] + dc

        if 0 <= r < SIZE and 0 <= c < SIZE:
            yield r, c


# ==========================================================
# 4. HEURISTIC FUNCTIONS
# ==========================================================

def heuristic(grid, node, goal, kind):
    """Calculate Manhattan or risk-aware heuristic."""

    # Manhattan distance
    distance = (
        abs(node[0] - goal[0])
        + abs(node[1] - goal[1])
    )

    # Heuristic 1
    if kind == 1:
        return distance

    # Heuristic 2
    if kind == 2:

        hazard_count = sum(
            grid[r][c] == "H"
            for r, c in adjacent(node)
        )

        return distance + ALPHA * hazard_count

    raise ValueError("Unknown heuristic.")


# ==========================================================
# 5. GREEDY BEST-FIRST SEARCH
# ==========================================================

def gbfs(grid, start, goal, kind):
    """
    Execute Greedy Best-First Search.

    Returns:
        path: Actual reconstructed path to the goal.
        explored: Nodes explored during the search.

    If the goal is unreachable, path is None.
    """

    serial = count()

    # Priority queue: (heuristic, insertion order, node)
    frontier = [
        (
            heuristic(grid, start, goal, kind),
            next(serial),
            start
        )
    ]

    # Store parent nodes for path reconstruction
    parent = {start: None}

    explored = []

    while frontier:

        # Select node with minimum heuristic value
        _, _, node = heapq.heappop(frontier)

        explored.append(node)

        # Check whether goal is reached
        if node == goal:

            path = []

            while node is not None:
                path.append(node)
                node = parent[node]

            return path[::-1], explored

        # Explore neighboring cells
        for r, c in adjacent(node):

            neighbor = (r, c)

            # Avoid blocked and previously discovered cells
            if (
                grid[r][c] != "#"
                and neighbor not in parent
            ):

                parent[neighbor] = node

                h = heuristic(
                    grid, neighbor, goal, kind
                )

                heapq.heappush(
                    frontier,
                    (h, next(serial), neighbor)
                )

    # Goal is unreachable
    return None, explored


# ==========================================================
# 6. MULTI-FIRE ROBOT SIMULATION
# ==========================================================

def simulate(original, start, fires, kind):
    """Simulate the robot until all reachable fires are cleared."""

    # Independent grid for each heuristic
    grid = [row[:] for row in original]

    remaining = set(fires)
    current = start

    order = []
    failed = []
    stages = []

    route = [start]

    hazards = 0
    steps = 0
    explored_total = 0

    while remaining:

        # Calculate heuristic for each remaining fire
        scores = {
            fire: heuristic(grid, current, fire, kind)
            for fire in sorted(remaining)
        }

        # Select fire with minimum heuristic
        # Coordinate order resolves equal scores
        goal = min(
            scores,
            key=lambda fire: (scores[fire], fire)
        )

        # Execute GBFS
        path, explored = gbfs(
            grid, current, goal, kind
        )

        explored_total += len(explored)

        # Record current search stage
        stage = {
            "start": current,
            "goal": goal,
            "scores": scores,
            "explored": explored,
            "path": path,
            "steps": 0,
            "hazards": 0,
            "cleared": []
        }

        # Handle unreachable fire
        if path is None:

            failed.append(goal)
            remaining.remove(goal)

        else:

            actual = [current]

            # Traverse the reconstructed path
            for r, c in path[1:]:

                current = (r, c)
                actual.append(current)

                # Record hazardous-cell exposure
                if grid[r][c] == "H":
                    stage["hazards"] += 1

                # Extinguish an encountered fire
                if current in remaining:

                    remaining.remove(current)

                    # Convert fire into safe passage
                    grid[r][c] = "."

                    order.append(current)
                    stage["cleared"].append(current)

                    # Recalculate goals after clearing a fire
                    break

            stage["path"] = actual
            stage["steps"] = len(actual) - 1

            route.extend(actual[1:])

            steps += stage["steps"]
            hazards += stage["hazards"]

        stages.append(stage)

    return {
        "kind": kind,
        "stages": stages,
        "order": order,
        "failed": failed,
        "route": route,
        "steps": steps,
        "hazards": hazards,
        "explored": explored_total,
        "cost": steps
    }


# ==========================================================
# 7. OUTPUT REPORT GENERATION
# ==========================================================

def generate_report(grid, results):
    """Generate detailed simulation and comparison report."""

    lines = [
        "PS03 - RESCUE ROBOT",
        "=" * 60,
        "",
        "WAREHOUSE GRID",
        "-" * 60
    ]

    # Display original warehouse
    lines.extend(
        " ".join(row) for row in grid
    )

    for result in results:

        if result["kind"] == 1:
            name = "HEURISTIC 1 - MANHATTAN DISTANCE"
        else:
            name = "HEURISTIC 2 - RISK-AWARE HEURISTIC"

        lines.extend([
            "",
            "=" * 60,
            name,
            "=" * 60
        ])

        # Display individual search stages
        for i, stage in enumerate(
            result["stages"], 1
        ):

            lines.extend([
                "",
                f"Stage {i}",
                "-" * 60,
                f"Starting position: {stage['start']}",
                f"Heuristic scores: {stage['scores']}",
                f"Selected fire: {stage['goal']}",
                f"Nodes explored: {stage['explored']}",
                f"Number of nodes explored: "
                f"{len(stage['explored'])}"
            ])

            if stage["path"] is None:
                lines.append(
                    "Traversal path: UNREACHABLE"
                )
            else:
                lines.append(
                    f"Traversal path: {stage['path']}"
                )

            lines.extend([
                f"Fire extinguished: {stage['cleared']}",
                f"Steps taken: {stage['steps']}",
                f"Hazardous zones traversed: "
                f"{stage['hazards']}",
                f"Movement cost: {stage['steps']}"
            ])

        # Display overall heuristic results
        lines.extend([
            "",
            "SIMULATION SUMMARY",
            "-" * 60,
            f"Complete route: {result['route']}",
            f"Extinguishing order: {result['order']}",
            f"Fires extinguished: {len(result['order'])}",
            f"Unreachable fires: {result['failed']}",
            f"All fires reachable: {not result['failed']}",
            f"Total steps: {result['steps']}",
            f"Total movement cost: {result['cost']}",
            f"Total hazardous zones traversed: "
            f"{result['hazards']}",
            f"Total nodes explored: {result['explored']}"
        ])

    # Performance comparison
    h1, h2 = results

    lines.extend([
        "",
        "=" * 60,
        "PERFORMANCE COMPARISON",
        "=" * 60,
        f"{'Metric':<30}{'Manhattan':>12}{'Risk-aware':>12}",
        "-" * 60
    ])

    metrics = [
        (
            "Fires extinguished",
            len(h1["order"]),
            len(h2["order"])
        ),
        (
            "Total steps",
            h1["steps"],
            h2["steps"]
        ),
        (
            "Movement cost",
            h1["cost"],
            h2["cost"]
        ),
        (
            "Hazardous zones traversed",
            h1["hazards"],
            h2["hazards"]
        ),
        (
            "Nodes explored",
            h1["explored"],
            h2["explored"]
        ),
        (
            "Unreachable fires",
            len(h1["failed"]),
            len(h2["failed"])
        )
    ]

    for label, value1, value2 in metrics:

        lines.append(
            f"{label:<30}{value1:>12}{value2:>12}"
        )

    lines.append("=" * 60)

    return "\n".join(lines) + "\n"


# ==========================================================
# 8. MAIN FUNCTION
# ==========================================================

def main():
    """Main program execution."""

    parser = argparse.ArgumentParser(
        description="PS03 - Rescue Robot using GBFS"
    )

    parser.add_argument(
        "input",
        nargs="?",
        default="inputPS03.txt"
    )

    parser.add_argument(
        "output",
        nargs="?",
        default="outputPS03.txt"
    )

    args = parser.parse_args()

    try:

        # Read and validate input
        grid, start, fires = read_input(args.input)

        # Execute both heuristics independently
        results = [
            simulate(grid, start, fires, 1),
            simulate(grid, start, fires, 2)
        ]

        # Generate report
        report = generate_report(grid, results)

        # Save report to output file
        Path(args.output).write_text(
            report,
            encoding="utf-8"
        )

        # Display report in terminal
        print(report, end="")

        print(
            f"\nOutput successfully saved to: {args.output}"
        )

    except (OSError, ValueError) as exc:

        parser.exit(
            1,
            f"Error: {exc}\n"
        )


# ==========================================================
# PROGRAM ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()

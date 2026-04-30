"""
A* Search Algorithm Implementation
"""

import heapq
from typing import Dict, List, Tuple, Optional, Callable
from .grid_world import GridWorld


def a_star(
    world: GridWorld,
    start: Tuple[int, int],
    goal: Tuple[int, int],
    heuristic: Callable,
    use_optimization: bool = True,
    verbose: bool = False
) -> Tuple[Optional[List[Tuple[int, int]]], int, float]:
    """
    A* search algorithm with optional closed set optimization.

    Args:
        world: GridWorld instance
        start: Starting position (x, y)
        goal: Goal position (x, y)
        heuristic: Heuristic function h(n)
        use_optimization: If True, use closed set
        verbose: Print progress

    Returns:
        (path, expansions, cost)
    """

    # Priority queue: (f_score, g_score, node)
    open_set = []
    heapq.heappush(open_set, (heuristic(start, goal), 0, start))

    # Cost from start to node
    g_score: Dict[Tuple[int, int], float] = {start: 0}

    # Parent tracking for path reconstruction
    parent: Dict[Tuple[int, int], Optional[Tuple[int, int]]] = {start: None}

    # Tracking expansions
    expansions = 0

    # Closed set (visited nodes)
    closed_set = set()

    if verbose:
        print(f"Starting A* using {heuristic.__name__}")

    while open_set:
        f, g, current = heapq.heappop(open_set)

        # Goal test
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()

            if verbose:
                print(f"Goal reached after expanding {expansions} nodes")

            return path, expansions, g_score[goal]

        # Skip if already processed
        if use_optimization and current in closed_set:
            continue

        closed_set.add(current)
        expansions += 1

        # Explore neighbors
        for neighbor in world.neighbors(current):
            tentative_g = g_score[current] + 1  # step cost

            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(open_set, (f_score, tentative_g, neighbor))
                parent[neighbor] = current

    if verbose:
        print("No path found")

    return None, expansions, float("inf")
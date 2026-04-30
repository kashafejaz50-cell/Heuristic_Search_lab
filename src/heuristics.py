"""
Heuristic Functions for A* Search
"""

import math
from typing import Tuple


def heuristic_zero(node: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """Zero heuristic (Dijkstra behavior)."""
    return 0.0


def heuristic_manhattan(node: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """Manhattan distance heuristic."""
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])


def heuristic_euclidean(node: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """Euclidean distance heuristic."""
    return math.hypot(node[0] - goal[0], node[1] - goal[1])


def heuristic_chebyshev(node: Tuple[int, int], goal: Tuple[int, int]) -> float:
    """Chebyshev distance heuristic."""
    return max(abs(node[0] - goal[0]), abs(node[1] - goal[1]))


# Dictionary for easy access
HEURISTICS = {
    "zero": heuristic_zero,
    "manhattan": heuristic_manhattan,
    "euclidean": heuristic_euclidean,
    "chebyshev": heuristic_chebyshev
}


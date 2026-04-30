#!/usr/bin/env python3

"""
Complete experiment suite for heuristic search evaluation.
"""

import sys
import os
import json
import pandas as pd
from datetime import datetime

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.grid_world import GridWorld
from src.evaluator import HeuristicEvaluator
from src.visualizer import PathVisualizer
from src.heuristics import HEURISTICS


def run_comprehensive_experiments():
    """Run all experiments and save results."""

    # Create results directories
    os.makedirs("results/data", exist_ok=True)
    os.makedirs("results/figures", exist_ok=True)

    # Maze configurations
    maze_configs = [
        ("empty", 15, (0, 0), (14, 14)),
        ("sparse", 15, (0, 0), (14, 14)),
        ("dense", 15, (0, 0), (14, 14)),
        ("spiral", 15, (0, 0), (14, 14)),
        ("default", 15, (0, 0), (14, 14)),
    ]

    all_results = {}

    for maze_name, size, start, goal in maze_configs:

        print("\n" + "=" * 60)
        print(f"Testing on {maze_name.upper()} maze")
        print("=" * 60)

        # Create world
        world = GridWorld.create_maze(maze_name, size)

        # Visualize
        PathVisualizer.visualize_world(
            world,
            start=start,
            goal=goal,
            title=f"{maze_name.capitalize()} Maze"
        )

        # Run evaluation
        evaluator = HeuristicEvaluator(world, start, goal)
        results = evaluator.compare_all(test_optimization=True)

        # Admissibility test
        print("\n📊 Admissibility Test:")

        for h_name in ["zero", "manhattan", "euclidean", "chebyshev"]:
            heuristic = HEURISTICS[h_name]

            is_adm, opt_cost, h_cost = evaluator.test_admissibility(heuristic)

            status = "✅" if is_adm else "❌"

            print(
                f"  {status} {h_name:12} | "
                f"Optimal: {opt_cost} | "
                f"Heuristic: {h_cost}"
            )

        all_results[maze_name] = results

        # Save CSV
        df = pd.DataFrame(results)
        df.to_csv(f"results/data/{maze_name}_results.csv", index=False)

    # Save summary
    summary = {
        "timestamp": datetime.now().isoformat(),
        "mazes_tested": len(maze_configs),
        "results": all_results,
    }

    with open("results/data/experiment_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n✅ All experiments completed!")
    print("📁 Results saved in results/data/")


if __name__ == "__main__":
    run_comprehensive_experiments()
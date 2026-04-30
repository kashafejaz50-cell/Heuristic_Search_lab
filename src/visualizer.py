"""
Visualization Tools for Pathfinding
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Circle
from typing import List, Tuple, Optional, Dict

from .grid_world import GridWorld


class PathVisualizer:
    """
    Visualize grid worlds, paths, and heuristic heatmaps.
    """

    @staticmethod
    def visualize_world(
        world: GridWorld,
        path: Optional[List[Tuple[int, int]]] = None,
        start: Optional[Tuple[int, int]] = None,
        goal: Optional[Tuple[int, int]] = None,
        title: str = "Grid World",
        figsize: Tuple[int, int] = (10, 10)
    ):
        fig, ax = plt.subplots(1, 1, figsize=figsize)

        # Draw grid
        for x in range(world.width):
            for y in range(world.height):
                if (x, y) in world.obstacles:
                    rect = Rectangle((x, y), 1, 1, facecolor='black', edgecolor='gray')
                else:
                    rect = Rectangle((x, y), 1, 1, facecolor='white', edgecolor='lightgray')
                ax.add_patch(rect)

        # Draw path
        if path:
            path_x = [p[0] + 0.5 for p in path]
            path_y = [p[1] + 0.5 for p in path]
            ax.plot(path_x, path_y, 'b-', linewidth=3, alpha=0.7)
            ax.scatter(path_x, path_y, c='blue', s=50, alpha=0.7)

        # Draw start
        if start:
            circle = Circle(
                (start[0] + 0.5, start[1] + 0.5),
                0.3,
                facecolor='green',
                edgecolor='darkgreen',
                linewidth=2
            )
            ax.add_patch(circle)
            ax.text(
                start[0] + 0.5,
                start[1] + 0.5,
                'S',
                ha='center',
                va='center',
                fontweight='bold',
                color='white'
            )

        # Draw goal
        if goal:
            circle = Circle(
                (goal[0] + 0.5, goal[1] + 0.5),
                0.3,
                facecolor='red',
                edgecolor='darkred',
                linewidth=2
            )
            ax.add_patch(circle)
            ax.text(
                goal[0] + 0.5,
                goal[1] + 0.5,
                'G',
                ha='center',
                va='center',
                fontweight='bold',
                color='white'
            )

        ax.set_xlim(0, world.width)
        ax.set_ylim(0, world.height)
        ax.set_xticks(range(world.width + 1))
        ax.set_yticks(range(world.height + 1))
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.set_aspect('equal')
        ax.set_title(title, fontsize=14, fontweight='bold')

        plt.tight_layout()
        plt.show()

    @staticmethod
    def visualize_heuristic(
        world: GridWorld,
        heuristic,
        goal: Tuple[int, int],
        title: str = "Heuristic Heatmap",
        figsize: Tuple[int, int] = (10, 8)
    ):
        heatmap = np.zeros((world.height, world.width))

        for x in range(world.width):
            for y in range(world.height):
                if world.is_valid(x, y):
                    heatmap[y, x] = heuristic((x, y), goal)
                else:
                    heatmap[y, x] = np.nan

        fig, ax = plt.subplots(1, 1, figsize=figsize)
        im = ax.imshow(heatmap, origin='lower', cmap='viridis', alpha=0.8)

        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Heuristic Value', fontsize=12)

        ax.plot(goal[0], goal[1], 'r*', markersize=15, label='Goal')

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('X coordinate')
        ax.set_ylabel('Y coordinate')
        ax.legend()

        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_comparison(results: List[Dict], figsize: Tuple[int, int] = (14, 6)):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)

        labels = [
            f"{r['heuristic'].replace('heuristic_', '')}\n(Opt={r['optimization']})"
            for r in results
        ]

        expansions = [r['expansions_mean'] for r in results]
        times = [r['time_mean'] for r in results]

        # Expansions plot
        bars1 = ax1.bar(labels, expansions)
        ax1.set_ylabel('Node Expansions')
        ax1.set_title('Algorithmic Efficiency')
        ax1.tick_params(axis='x', rotation=45)
        ax1.grid(axis='y', alpha=0.3)

        for bar, exp in zip(bars1, expansions):
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{int(exp)}",
                ha='center',
                va='bottom'
            )

        # Time plot
        bars2 = ax2.bar(labels, times)
        ax2.set_ylabel('Time (milliseconds)')
        ax2.set_title('Practical Speed')
        ax2.tick_params(axis='x', rotation=45)
        ax2.grid(axis='y', alpha=0.3)

        for bar, t in zip(bars2, times):
            ax2.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{t:.1f}",
                ha='center',
                va='bottom'
            )

        plt.suptitle('A* Heuristic Performance Comparison', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
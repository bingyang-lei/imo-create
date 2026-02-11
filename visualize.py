"""
可视化L形块覆盖黑格的结果
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from typing import List, Tuple, Optional

Point = Tuple[int, int]
FIG_DIR = "./figure"


def plot_coverage(
    n: int,
    m: int,
    placements: Optional[List[Tuple[Point, ...]]],
    filename: str,
    shape_type: str = "L",
) -> str:
    """
    绘制棋盘及块覆盖方案。
    - 黑格用深色表示，白格用浅色表示
    - 每个块用不同颜色填充
    - shape_type: "L" 或 "T"
    """
    os.makedirs(FIG_DIR, exist_ok=True)

    fig, ax = plt.subplots(figsize=(m * 0.8, n * 0.8))

    # 棋盘坐标：行0在顶部
    ax.set_xlim(0, m)
    ax.set_ylim(0, n)
    ax.set_aspect("equal")

    # 绘制棋盘底色（黑白交替）
    for r in range(n):
        for c in range(m):
            if (r + c) % 2 == 0:
                color = "#2d2d2d"  # 黑格
            else:
                color = "#f0f0f0"  # 白格
            ax.add_patch(
                Rectangle(
                    (c, n - r - 1),
                    1,
                    1,
                    facecolor=color,
                    edgecolor="gray",
                    linewidth=0.5,
                )
            )

    # 绘制块（L形或T形）
    palette = [
        "cornflowerblue",
        "lightcoral",
        "lightgreen",
        "plum",
        "khaki",
        "lightsalmon",
        "lightseagreen",
        "thistle",
        "wheat",
        "lightsteelblue",
    ]

    if placements:
        for i, piece in enumerate(placements):
            color = palette[i % len(palette)]
            for (r, c) in piece:
                # 转换为绘图坐标（y轴向下）
                ax.add_patch(
                    Rectangle(
                        (c, n - r - 1),
                        1,
                        1,
                        facecolor=color,
                        alpha=0.75,
                        edgecolor="black",
                        linewidth=1,
                    )
                )

    ax.set_xticks(range(m + 1))
    ax.set_yticks(range(n + 1))
    ax.grid(True, linestyle="-", linewidth=0.5, color="gray", alpha=0.5)

    count = len(placements) if placements else 0
    shape_label = "L-tromino" if shape_type == "L" else "T-tetromino"
    ax.set_title(f"{shape_label} black cover: {n}x{m} board, {count} pieces")

    filepath = os.path.join(FIG_DIR, filename)
    plt.savefig(filepath, bbox_inches="tight", dpi=150)
    plt.close()
    return filepath

#!/usr/bin/env python3
"""
主程序：在 n×m 棋盘上，用L形或T形块覆盖所有黑格，求最小块数。

用法：
    python main.py n m [shape]
    或
    python main.py  # 交互输入 n, m, shape

参数：
    n, m: 棋盘行列数
    shape: 块形状，"L"（3格L形）或 "T"（4格T形），默认 "L"

输出：
    - 问题描述（形式化 prompt）
    - 求解结果（\boxed{答案}）
    - 可视化图像输出到 ./figure/ 文件夹
"""

import sys
import os

# 确保从脚本所在目录运行
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)

from solver import solve_min_cover
from visualize import plot_coverage

# 块形状变量：'L' 为L形（3格），'T' 为T形（4格）
SHAPE_TYPE = "L"


def render_problem_description(n: int, m: int, shape_type: str) -> str:
    """生成形式化的问题描述，用变量 n, m 和 shape 替换占位符。"""
    if shape_type == "L":
        shape_desc = (
            "an L-shaped figure consisting of three unit squares "
            "(obtained from a 2x2 square by removing one unit square)"
        )
    else:
        shape_desc = (
            "a T-shaped figure consisting of four unit squares "
            "(three in a row with one attached below the center)"
        )

    return f"""Your job is to compute the minimum number of non-overlapping copies of the given shape that can be placed in the grid to completely cover all black squares, and visualize one optimal arrangement.

Task:
You must plot the final figure whenever a grid/shape is involved, and output the numeric answer in \\boxed{{...}}.

Problem Setup:
Consider an {n}x{m} grid of unit squares with alternating black and white coloring (the top-left corner is black). The shape is {shape_desc}. Rotations of the shape are allowed by 90°, 180°, or 270°. Reflections are allowed. A placement is one copy of the shape mapped onto unit squares of the grid, and different positions or orientations are considered distinct placements. Every unit square of the shape must lie within the grid, no two placements may cover the same unit square. Blocks may cover both black and white squares, but the goal is to completely cover all black squares. Among all non-overlapping collections of placements that cover every black square, minimize the number of shapes.

Requirements:
- Build the grid data in code (with alternating black/white coloring)
- Plot the final figure with matplotlib
- Shade one valid minimum covering using the shape
- Compute the minimum number of shapes needed to cover all black squares
- Put all numeric answers in \\boxed{{...}}

Question:
What is the minimum number of such shapes that can be placed without overlap to completely cover all black squares?"""


def main():
    shape_type = SHAPE_TYPE
    if len(sys.argv) >= 3:
        try:
            n = int(sys.argv[1])
            m = int(sys.argv[2])
            if len(sys.argv) >= 4:
                shape_type = sys.argv[3].upper()  # 命令行覆盖 SHAPE_TYPE
        except ValueError:
            print("用法: python main.py n m [L|T]")
            sys.exit(1)
    else:
        try:
            n = int(input("请输入 n (行数): "))
            m = int(input("请输入 m (列数): "))
            s = input("请输入块形状 (L/T，默认L): ").strip().upper()
            if s in ("L", "T"):
                shape_type = s
        except (ValueError, EOFError):
            print("用法: python main.py n m [L|T]")
            sys.exit(1)

    if shape_type not in ("L", "T"):
        print("块形状必须为 L 或 T")
        sys.exit(1)

    if n <= 0 or m <= 0:
        print("n 和 m 必须为正整数")
        sys.exit(1)

    result, placements = solve_min_cover(n, m, shape_type)

    if result is None:
        answer = "IMPOSSIBLE"
    else:
        answer = str(result)

    # 输出问题描述和求解结果，清晰分开
    print("### 问题描述")
    print("```")
    print(render_problem_description(n, m, shape_type))
    print("```")
    print()
    print("### 求解结果")
    print("```")
    print(f"\\boxed{{{answer}}}")
    print("```")

    # 生成可视化图像到 figure 文件夹
    shape_name = "L_tromino" if shape_type == "L" else "T_tetromino"
    filename = f"{shape_name}_black_cover_{n}_{m}_{answer}.png"
    plot_coverage(n, m, placements, filename, shape_type)


if __name__ == "__main__":
    main()

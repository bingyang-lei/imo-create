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
    - 答案输出到 shell（格式：\boxed{答案}）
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

    # 只输出答案，格式如 x_pentomino_cases.md
    print(f"\\boxed{{{answer}}}")

    # 生成可视化图像到 figure 文件夹
    shape_name = "L_tromino" if shape_type == "L" else "T_tetromino"
    filename = f"{shape_name}_black_cover_{n}_{m}_{answer}.png"
    plot_coverage(n, m, placements, filename, shape_type)


if __name__ == "__main__":
    main()

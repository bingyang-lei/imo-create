"""
L/T形块覆盖黑格问题求解器

在 n×m 棋盘上，黑白交替染色（左上角为黑），用L形或T形块不重叠覆盖，
求完全覆盖所有黑格的最小块数。

- L形：3格，最多覆盖2个黑格
- T形：4格，最多覆盖3个黑格
"""

from typing import List, Set, Tuple, Optional, Literal

Point = Tuple[int, int]
ShapeType = Literal["L", "T"]

# L形块（L-tromino）的4种旋转形态（相对坐标）
L_TROMINO_OFFSETS = [
    [(0, 0), (1, 0), (0, 1)],   # L 形
    [(0, 0), (0, 1), (1, 1)],   # 旋转90°
    [(0, 0), (1, 0), (1, 1)],   # 旋转180°
    [(1, 0), (0, 1), (1, 1)],   # 旋转270°
]

# T形块（T-tetromino）的4种旋转形态（相对坐标）
T_TETROMINO_OFFSETS = [
    [(0, 0), (1, 0), (2, 0), (1, 1)],   # T 形，竖干向下
    [(0, 0), (0, 1), (0, 2), (1, 1)],   # 旋转90°，竖干向右
    [(0, 1), (1, 0), (1, 1), (2, 1)],   # 旋转180°，竖干向上
    [(0, 1), (1, 0), (1, 1), (1, 2)],   # 旋转270°，竖干向左
]

SHAPE_OFFSETS: dict = {
    "L": L_TROMINO_OFFSETS,
    "T": T_TETROMINO_OFFSETS,
}

# 每种形状最多覆盖的黑格数（棋盘上相邻格颜色不同）
MAX_BLACK_PER_SHAPE = {"L": 2, "T": 3}


def get_black_squares(n: int, m: int) -> Set[Point]:
    """获取棋盘上所有黑格（左上角为黑，即 (r+c)%2==0）"""
    return {(r, c) for r in range(n) for c in range(m) if (r + c) % 2 == 0}


def generate_all_placements(n: int, m: int, shape_type: ShapeType = "L") -> List[Tuple[Point, ...]]:
    """生成所有合法的块放置方案（不要求仅覆盖黑格）"""
    placements = []
    offsets_list = SHAPE_OFFSETS[shape_type]
    for offsets in offsets_list:
        max_dr = max(r for r, _ in offsets)
        max_dc = max(c for _, c in offsets)
        if n <= max_dr or m <= max_dc:
            continue
        for r0 in range(n - max_dr):
            for c0 in range(m - max_dc):
                cells = tuple((r0 + r, c0 + c) for r, c in offsets)
                placements.append(cells)
    return placements


def solve_min_cover(
    n: int, m: int, shape_type: ShapeType = "L"
) -> Tuple[Optional[int], Optional[List[Tuple[Point, ...]]]]:
    """
    求完全覆盖所有黑格的最小块数。
    shape_type: "L" 或 "T"，指定使用的块形状。
    返回 (最小块数, 一种最优放置方案)，若无解返回 (None, None)。
    """
    black = get_black_squares(n, m)
    num_black = len(black)
    if num_black == 0:
        return 0, []

    max_black = MAX_BLACK_PER_SHAPE[shape_type]
    # 下界：每个块最多覆盖 max_black 个黑格
    lower = (num_black + max_black - 1) // max_black

    placements = generate_all_placements(n, m, shape_type)

    # 为每个黑格建立覆盖它的放置索引（该放置至少覆盖该黑格）
    placements_by_black: dict = {}
    for p in placements:
        black_covered = [c for c in p if c in black]
        if black_covered:
            for cell in black_covered:
                placements_by_black.setdefault(cell, []).append(p)

    best: Optional[List[Tuple[Point, ...]]] = None
    best_count = float("inf")

    def backtrack(
        remaining_black: Set[Point],
        used_cells: Set[Point],
        cur: List[Tuple[Point, ...]],
    ) -> None:
        nonlocal best, best_count
        if not remaining_black:
            if len(cur) < best_count:
                best_count = len(cur)
                best = cur.copy()
            return
        if len(cur) >= best_count:
            return
        if len(cur) + (len(remaining_black) + max_black - 1) // max_black >= best_count:
            return

        anchor = min(remaining_black)
        for placement in placements_by_black.get(anchor, []):
            cells_tuple = placement
            cells_set = set(cells_tuple)
            if cells_set & used_cells:
                continue
            black_in_placement = cells_set & remaining_black
            if not black_in_placement:
                continue

            new_remaining = remaining_black - black_in_placement
            new_used = used_cells | cells_set
            cur.append(placement)
            backtrack(new_remaining, new_used, cur)
            cur.pop()

    backtrack(black, set(), [])
    if best is not None:
        return best_count, best
    return None, None

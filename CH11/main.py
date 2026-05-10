# ===========================================================================
# Knapsack Problem — Dynamic Programming
# ---------------------------------------------------------------------------
# Follow Instructions.md step by step. There are 11 TODOs total.
# Replace each "TODO N" block with the code shown in the instructions.
# Do NOT change the items list or the capacity at the bottom.
# ===========================================================================


# ---------------------------------------------------------------------------
# PART 1 — helper function
# ---------------------------------------------------------------------------
def calculate_total_value(solution, items):
    """
    Add up the dollar value of every item name in `solution`.

    Parameters
    ----------
    solution : list[str]
        A list of item names, e.g. ["GUITAR", "LAPTOP"].
    items : list[tuple[str, int, int]]
        The full (name, weight, value) list.

    Returns
    -------
    int
        Sum of values for every name found in `solution`.
    """
    # TODO 1 — iterate over items; if the item's name is in solution, add its value.
    total = 0
    for name, weight, value in items:
        if name in solution:
            total += value
    return total


# ---------------------------------------------------------------------------
# PART 2 — fill the DP grid
# ---------------------------------------------------------------------------
def knapsack(items, capacity):
    """
    Build a 2D grid where grid[i][w] is the best list of item names
    using only the first i items and a weight budget of w.
    """
    n = len(items)
    # grid[i][w] starts empty; we'll fill it row by row.
    grid = [[[] for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item_name, weight, value = items[i - 1]
        for w in range(1, capacity + 1):
            if weight > w:
                # TODO 2 — item is too heavy; copy the best solution from the row above.
                grid[i][w] = grid[i - 1][w]
            else:
                # TODO 3 — build the two candidate solutions (each is a LIST of names).
                # "include": take this item + best solution for remaining weight above
                include_solution = grid[i - 1][w - weight] + [item_name]
                # "exclude": just inherit the best solution without this item
                exclude_solution = grid[i - 1][w]

                # TODO 4 — compute each candidate's dollar value (each is an INTEGER).
                include_value = calculate_total_value(include_solution, items)
                exclude_value = calculate_total_value(exclude_solution, items)

                # TODO 5 — store whichever solution has the higher value in grid[i][w].
                if include_value > exclude_value:
                    grid[i][w] = include_solution
                else:
                    grid[i][w] = exclude_solution

    return grid


# ---------------------------------------------------------------------------
# PART 3 — pretty-print the grid
# ---------------------------------------------------------------------------
def display_grid(grid, items):
    n = len(items)
    cell_width = 12

    # TODO 6 — build the header row: capacity numbers 1..capacity,
    # each right-aligned in cell_width characters.
    capacity = len(grid[0]) - 1
    header = "".join(str(w).rjust(cell_width) for w in range(1, capacity + 1))

    print(" " * cell_width + header)

    for i in range(1, n + 1):
        # TODO 7 — start each data row with the item name, LEFT-aligned in cell_width.
        row = items[i - 1][0].ljust(cell_width)

        for cell in grid[i][1:]:
            if cell:
                # TODO 8 — format non-empty cell as "$VALUE(INITIALS)", right-aligned.
                cell_value = calculate_total_value(cell, items)
                initials = "".join(name[0] for name in cell)
                formatted = f"${cell_value}({initials})"
                row += formatted.rjust(cell_width)
            else:
                # TODO 9 — empty cell still occupies cell_width chars.
                row += " " * cell_width

        print(row)


# ---------------------------------------------------------------------------
# PART 4 — run it
# ---------------------------------------------------------------------------
# Test data — do NOT modify these values.
items = [
    ("GUITAR",   1, 1500),
    ("STEREO",   4, 3000),
    ("LAPTOP",   3, 2000),
    ("iPHONE",   1, 2000),
    ("BOOK",     2,  100),
    ("GOLD BAR", 1, 30000),
]

capacity = 6

# TODO 10 — call knapsack and store the result.
grid = knapsack(items, capacity)

# TODO 11 — display the finished grid.
display_grid(grid, items)

# ---------------------------------------------------------------------------
# Bonus: print the optimal solution
# ---------------------------------------------------------------------------
best = grid[len(items)][capacity]
best_value = calculate_total_value(best, items)
print(f"\nOptimal items:  {best}")
print(f"Optimal value:  ${best_value:,}")
print(f"Total weight:   {sum(w for name, w, v in items if name in best)} / {capacity}")
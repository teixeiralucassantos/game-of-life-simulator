"""Conway's Game of Life, built from scratch on a sparse infinite
grid: a cellular automaton where a cell's next state depends only
on its own state and its 8 neighbors' live/dead count - living
cells with 2 or 3 live neighbors survive, dead cells with exactly
3 live neighbors become alive, and every other cell dies or stays
dead. Representing the board as a set of live-cell coordinates,
rather than a fixed-size 2D array, means the grid is effectively
infinite and only as much memory as there are actually live cells
is ever used."""

from __future__ import annotations

from collections import Counter

__all__ = ["step", "run", "normalize"]

_NEIGHBOR_OFFSETS = [
    (dx, dy)
    for dx in (-1, 0, 1)
    for dy in (-1, 0, 1)
    if (dx, dy) != (0, 0)
]


def step(live_cells: frozenset[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    """Advances the board by one generation. Only cells that are
    either currently alive or adjacent to a live cell can possibly
    change state or become alive next generation - every other
    cell in the (conceptually infinite) grid stays dead and never
    needs to be considered at all, which is what makes the sparse
    representation viable regardless of how far live cells spread.

    A neighbor-count tally built by iterating only over live cells'
    neighbor offsets (rather than scanning the whole grid) gives,
    for every cell within one step of a live cell, exactly how many
    live neighbors it has - from which the standard rules
    determine who lives, dies, or is born.
    """
    neighbor_counts: Counter = Counter()
    for x, y in live_cells:
        for dx, dy in _NEIGHBOR_OFFSETS:
            neighbor_counts[(x + dx, y + dy)] += 1

    next_generation = set()
    for cell, count in neighbor_counts.items():
        if count == 3 or (count == 2 and cell in live_cells):
            next_generation.add(cell)

    return frozenset(next_generation)


def run(live_cells: frozenset[tuple[int, int]], generations: int) -> frozenset[tuple[int, int]]:
    """Advances the board by `generations` steps."""
    for _ in range(generations):
        live_cells = step(live_cells)
    return live_cells


def normalize(live_cells: frozenset[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    """Shifts a set of live cells so its bounding box's minimum
    corner sits at (0, 0) - useful for comparing two patterns (such
    as a glider before and after it has moved) for equality up to
    translation, since the sparse coordinate representation has no
    inherent origin."""
    if not live_cells:
        return frozenset()
    min_x = min(x for x, _ in live_cells)
    min_y = min(y for _, y in live_cells)
    return frozenset((x - min_x, y - min_y) for x, y in live_cells)

import random

from game_of_life_simulator import normalize, run, step


def _brute_force_step(live_cells, bound):
    next_generation = set()
    for x in range(-bound, bound + 1):
        for y in range(-bound, bound + 1):
            count = sum(
                1
                for dx in (-1, 0, 1)
                for dy in (-1, 0, 1)
                if (dx, dy) != (0, 0) and (x + dx, y + dy) in live_cells
            )
            alive = (x, y) in live_cells
            if count == 3 or (count == 2 and alive):
                next_generation.add((x, y))
    return frozenset(next_generation)


class TestClassicPatterns:
    def test_a_block_is_a_still_life(self):
        block = frozenset({(0, 0), (1, 0), (0, 1), (1, 1)})
        assert step(block) == block

    def test_a_blinker_oscillates_with_period_two(self):
        horizontal = frozenset({(0, 0), (1, 0), (2, 0)})
        vertical = frozenset({(1, -1), (1, 0), (1, 1)})
        assert step(horizontal) == vertical
        assert step(vertical) == horizontal

    def test_a_glider_moves_diagonally_every_four_generations(self):
        glider = frozenset({(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)})
        moved = run(glider, 4)
        shifted_glider = frozenset((x + 1, y + 1) for x, y in glider)
        assert moved == shifted_glider

    def test_an_isolated_cell_dies_from_underpopulation(self):
        assert step(frozenset({(0, 0)})) == frozenset()

    def test_an_empty_board_stays_empty(self):
        assert step(frozenset()) == frozenset()

    def test_three_cells_in_an_l_shape_become_a_block(self):
        l_shape = frozenset({(0, 0), (1, 0), (0, 1)})
        assert step(l_shape) == frozenset({(0, 0), (1, 0), (0, 1), (1, 1)})


class TestNormalize:
    def test_shifts_the_bounding_box_to_the_origin(self):
        cells = frozenset({(5, 5), (6, 5), (5, 6)})
        assert normalize(cells) == frozenset({(0, 0), (1, 0), (0, 1)})

    def test_an_empty_board_normalizes_to_empty(self):
        assert normalize(frozenset()) == frozenset()

    def test_a_glider_and_its_later_shifted_self_normalize_identically(self):
        glider = frozenset({(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)})
        moved = run(glider, 4)
        assert normalize(glider) == normalize(moved)


class TestRandomStressAgainstBruteForce:
    def test_many_random_patterns_match_a_dense_grid_brute_force_scan(self):
        """The core correctness property: the sparse, live-cells-
        only step function must produce exactly the same result as
        a brute-force scan over every cell in a sufficiently large
        bounded region of a dense grid - confirming the sparse
        representation never misses a cell that should come alive
        just outside the current live cells' immediate footprint."""
        rng = random.Random(1)
        for _ in range(50):
            n = rng.randint(0, 15)
            cells = frozenset(
                (rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(n)
            )
            assert step(cells) == _brute_force_step(cells, 7)

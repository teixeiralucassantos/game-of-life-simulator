# game-of-life-simulator

Conway's Game of Life, built entirely from scratch on a sparse
infinite grid: a cellular automaton where a cell's next state
depends only on its own state and its 8 neighbors' live/dead count.

## Decisions worth knowing

- **The board is a set of live-cell coordinates, not a fixed-size
  2D array.** This makes the grid effectively infinite - a glider
  can wander arbitrarily far from the origin over many generations
  without ever needing more memory than however many cells are
  actually alive.
- **Only cells alive or adjacent to a live cell are ever
  considered**, via a neighbor-count tally built by iterating over
  live cells' neighbor offsets rather than scanning the whole
  (conceptually infinite) grid - every other cell stays dead by
  default and never needs explicit checking.
- **`normalize` shifts a pattern's bounding box to the origin**,
  which is what lets a moving pattern (like a glider, which drifts
  diagonally every 4 generations) be compared against its earlier
  self "up to translation" - the sparse coordinate representation
  otherwise has no inherent origin to compare against directly.

## Usage

```python
from game_of_life_simulator import step, run, normalize

glider = frozenset({(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)})
step(glider)        # one generation forward
run(glider, 40)      # 40 generations forward
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a glider tracked over
40 generations on an effectively infinite grid, classic patterns
(a block still life, a blinker oscillator, underpopulation and
overpopulation death rules), and 50+ random patterns matched
against a brute-force scan over a bounded dense grid.

- `test_many_random_patterns_match_a_dense_grid_brute_force_scan`
  is the strongest available correctness check - confirming the
  sparse, live-cells-only computation never misses a cell that
  should come alive just outside the current live cells'
  immediate footprint, verified against literally checking every
  cell in a sufficiently large bounded region.
- `test_a_glider_moves_diagonally_every_four_generations` and the
  `normalize`-based identity check together confirm one of the
  most famous emergent behaviors in the whole automaton.

## Known limitations

- There is no rendering or visualization built in beyond what the
  demo script does ad hoc; this library only computes the next
  generation(s), leaving display entirely to the caller.
- `run` recomputes the full neighbor-count tally from scratch on
  every generation; there is no incremental update that tracks
  only the cells that actually changed between consecutive steps.

"""Conway's Game of Life on a sparse infinite grid, built from scratch."""

from .life import normalize, run, step

__version__ = "0.1.0"

__all__ = ["step", "run", "normalize"]

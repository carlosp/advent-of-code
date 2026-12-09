#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

UP = -1 + 0j
DOWN = 1 + 0j
LEFT = -1j
RIGHT = 1j
SHAPE_DIRECTIONS = {
	'#': set(),
	'.': { UP, DOWN, LEFT, RIGHT },
	'|': { UP, DOWN },
	'-': { LEFT, RIGHT },
	'F': { DOWN, RIGHT },
	'7': { DOWN, LEFT },
	'L': { UP, RIGHT },
	'J': { UP, LEFT }
}
BASE_PRINT_TIMES = {
	frozenset(SHAPE_DIRECTIONS[shape]): time
	for shape, time in {
		'|': 2,
		'-': 3,
		'F': 5,
		'7': 7,
		'L': 11,
		'J': 13
	}.items()
}

def findChainEnd(grid: dict[complex, set[complex]], origin: complex, direction: complex) -> complex:
	previous, current = origin, origin + direction

	while len(grid[current]) == 2:
		previous, current = current, current + (grid[current] - { previous - current }).pop()

	return current

def deduce(grid: dict[complex, set[complex]]) -> dict[complex, set[complex]]:
	prevGrid: dict[complex, set[complex]] = {}

	while prevGrid != grid:
		prevGrid = grid.copy()

		for position, directions in grid.items():
			if len(directions) > 2:
				linkableDirections = { direction for direction in directions if -direction in grid.get(position + direction, ()) }
				confirmedDirections = { direction for direction in linkableDirections if len(grid[position + direction]) == 2 }

				if len(confirmedDirections) == 2:
					linkableDirections = confirmedDirections
				elif len(confirmedDirections) == 1 and len(linkableDirections) > 2:
					linkableDirections.discard(findChainEnd(grid, position, confirmedDirections.pop()) - position)

				grid[position] = linkableDirections

	return grid

def calculatePrintingTime(tiles: list[str]) -> int:
	grid = { complex(row, col): SHAPE_DIRECTIONS[tile] for row, line in enumerate(tiles) for col, tile in enumerate(line) }

	return sum(
		int(1 + position.real + 1000 * position.imag) * BASE_PRINT_TIMES.get(frozenset(directions), 0)
		for position, directions in deduce(grid).items()
	)


if __name__ == '__main__':
	tiles = [line.strip() for line in sys.stdin.readlines()]

	print(calculatePrintingTime(tiles))

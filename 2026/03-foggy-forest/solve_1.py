#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import itertools
import sys

def countSquares(grid: list[str]) -> int:
	trees = { complex(row, col) for row, line in enumerate(grid) for col, cell in enumerate(line) if cell == '#' }
	numSquares = 0

	for tree, nextTree in itertools.permutations(trees, r=2):
		vector = nextTree - tree

		if vector.real == 0 and vector.imag > 0:
			offset = vector * -1j
			numSquares += tree + offset in trees and nextTree + offset in trees

	return numSquares


if __name__ == '__main__':
	grid = [line.strip() for line in sys.stdin.readlines()]

	print(countSquares(grid))

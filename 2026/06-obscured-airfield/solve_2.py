#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections
import itertools
import sys
from collections.abc import Callable

def parseInstructions(instructions: list[str]) -> dict[int, set[int]]:
	connections = collections.defaultdict(set)

	for source, targets in [line.split('-') for line in instructions]:
		for target in targets.split(','):
			connections[int(source)].add(int(target))
			connections[int(target)].add(int(source))

	return connections

def buildGrid(connections: dict[int, set[int]]) -> dict[int, complex]:
	position, direction = 0j, 1j
	positionIds, sideLength = {}, int(len(connections) ** 0.5) - 1
	nextCandidateIds = { next(id for id in connections if len(connections[id]) == 2) }

	while sideLength > 0:
		for _ in range(4):
			for _ in range(sideLength):
				adjacentIds = { positionIds.get(position + delta) for delta in [1, -1, 1j, -1j] }
				nextId = max(nextCandidateIds, key=lambda id: 4 - len(connections[id]) + len(connections[id] & adjacentIds))
				nextCandidateIds = connections[nextId] - set(positionIds.values())
				positionIds[position] = nextId
				position += direction

			direction *= -1j

		sideLength -= 2
		position += 1 + 1j

	positionIds[position] = nextCandidateIds.pop()

	return { id: position for position, id in positionIds.items() }

def findGridOrientation(grid: dict[int, complex], fixedPoints: tuple[complex, complex, complex]) -> Callable[[complex], complex]:
	for rotation, isFlipped in itertools.product([1, 1j, -1, -1j], [False, True]):
		transform = lambda x: (x.conjugate() if isFlipped else x) * rotation
		point1, point2, point3 = (transform(grid[id]) for id in [1, 2, 3])
		offset = fixedPoints[0] - point1

		if point2 + offset == fixedPoints[1] and point3 + offset == fixedPoints[2]:
			return lambda x: transform(x) + offset

	raise ValueError('No valid orientation found')

def findCoordinates(instructions: list[str], targetId: int, fixedPoints: tuple[complex, complex, complex]) -> complex:
	connections = parseInstructions(instructions)
	grid = buildGrid(connections)
	orientation = findGridOrientation(grid, fixedPoints)

	return orientation(grid[targetId])


if __name__ == '__main__':
	instructions = [line.strip() for line in sys.stdin.readlines()]

	# print('{0.real:.0f},{0.imag:.0f}'.format(findCoordinates(instructions, 7, (11 + 20j, 10 + 22j, 12 + 20j))))
	print('{0.real:.0f},{0.imag:.0f}'.format(findCoordinates(instructions, 2026, (47 + 30j, 29 + 59j, 56 + 35j))))

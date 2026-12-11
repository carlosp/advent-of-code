#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections
import heapq
import math
import sys

type Position = tuple[int, int]

def precomputeDistancesToShelter(tiles: dict[Position, str], destinations: dict[Position, list[Position]]) -> dict[Position, int]:
	shelterPositions = (position for position, tile in tiles.items() if tile == 'S')
	queue, distancesToShelter = collections.deque((position, 0) for position in shelterPositions), {}

	while queue:
		position, distance = queue.popleft()

		if position not in distancesToShelter:
			distancesToShelter[position] = distance
			queue.extend((nextPosition, distance + 1) for nextPosition in destinations[position])

	return distancesToShelter

def precomputeDestinations(tiles: dict[Position, str]) -> dict[Position, list[Position]]:
	return {
		(row, col): [
			(row, col) if tiles[(row + drow, col + dcol)] == '#' else (row + drow, col + dcol)
			for drow, dcol in [(0, 1), (0, -1), (1, 0), (-1, 0)]
		]
		for (row, col), tile in tiles.items()
		if tile != '#'
	}

def calculateMinInstructionsToShelter(region: list[str]) -> int:
	tiles = { (row, col): tile for row, line in enumerate(region) for col, tile in enumerate(line) }
	destinations = precomputeDestinations(tiles)
	distancesToShelter = precomputeDistancesToShelter(tiles, destinations)
	robotStartingPositions = tuple(position for position, tile in tiles.items() if tile == '@')
	heuristicCost = max(distancesToShelter[position] for position in robotStartingPositions)
	priorityQueue = [(heuristicCost, heuristicCost, 0, robotStartingPositions)]
	bestCosts = { robotStartingPositions: 0 }

	while True:
		_, heuristicCost, cost, robotPositions = heapq.heappop(priorityQueue)

		if cost == bestCosts[robotPositions]:
			if heuristicCost == 0:
				return cost

			for nextPositions in zip(*(destinations[position] for position in robotPositions)):
				if (nextCost := cost + 1) < bestCosts.get(nextPositions, math.inf):
					bestCosts[nextPositions] = nextCost
					nextHeuristicCost = max(distancesToShelter[position] for position in nextPositions)
					heapq.heappush(priorityQueue, (nextCost + nextHeuristicCost, nextHeuristicCost, nextCost, nextPositions))


if __name__ == '__main__':
	regions = sys.stdin.read().split('\n\n')

	print(math.prod(calculateMinInstructionsToShelter(region.splitlines()) for region in regions))

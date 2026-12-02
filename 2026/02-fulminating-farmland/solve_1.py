#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import itertools

WAYPOINT_PATTERN = 'roygbv'
WAYPOINT_DISTANCES = {
	(start, end): (endPos - startPos) % len(WAYPOINT_PATTERN) or len(WAYPOINT_PATTERN)
	for (startPos, start), (endPos, end) in itertools.product(enumerate(WAYPOINT_PATTERN), repeat=2)
}

def calculateTravelledDistance(program: str) -> int:
	return sum(
		WAYPOINT_DISTANCES[waypoints]
		for waypoints in itertools.pairwise(WAYPOINT_PATTERN[0] + program)
	)


if __name__ == '__main__':
	program = input()

	print(calculateTravelledDistance(program))

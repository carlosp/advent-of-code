#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections
import sys

def parseInstructions(instructions: list[str]) -> dict[int, set[int]]:
	connections = collections.defaultdict(set)

	for source, targets in [line.split('-') for line in instructions]:
		for target in targets.split(','):
			connections[int(source)].add(int(target))
			connections[int(target)].add(int(source))

	return connections

def findMiddleGridId(instructions: list[str]) -> int:
	connections = parseInstructions(instructions)
	prevLayer, nextLayer = set(), { id for id in connections if len(connections[id]) < 4 }

	while len(nextLayer) > 1:
		prevLayer, nextLayer = nextLayer, { *connections[id] for id in nextLayer } - prevLayer - nextLayer

	return nextLayer.pop()


if __name__ == '__main__':
	instructions = [line.strip() for line in sys.stdin.readlines()]

	print(findMiddleGridId(instructions))

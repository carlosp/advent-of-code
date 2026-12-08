#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import math

def computeLetter(seed: str, position: int) -> str:
	seedLength = len(seed)

	while position >= seedLength:
		step = (1 + math.isqrt(1 + 8 * (position - seedLength))) // 2
		stepEnd = seedLength - 1 + step * (step + 1) // 2
		position = step - 1 + stepEnd - position

	return seed[position]

def computePassword(seed: str, start: int, length: int) -> str:
	return ''.join(computeLetter(seed, position - 1) for position in range(start, start + length))


if __name__ == '__main__':
	seed = input().split(':')[1].strip()
	passwordStart, passwordLength = (int(line.split(':')[1]) for line in [input(), input()])

	print(computePassword(seed, 100_000_000_000_000 + passwordStart, passwordLength))

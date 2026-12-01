#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import collections
import math
import sys

def solve(containerIds: list[int]) -> int:
	return math.prod(id for id, _ in collections.Counter(containerIds).most_common()[-3:])


if __name__ == '__main__':
	containerIds = list(map(int, sys.stdin.readlines()))

	print(solve(containerIds))

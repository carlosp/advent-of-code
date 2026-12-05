#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from collections.abc import Callable

def parseButton(buttonDefinition: str) -> Callable[[int], int]:
	match list(buttonDefinition):
		case '[', a, ']':                  return lambda x: 10 * x + int(a)
		case '[', '*', a, ']':             return lambda x: x * int(a)
		case '[', '/', a, ']':             return lambda x: x // int(a)
		case '[', a, '-', '>', b, ']':     return lambda x: int(str(x).replace(a, b))
		case '[', 'o', 'c', 't', ']':      return lambda x: int(oct(x)[2:])
		case '[', 'b', 'k', 's', 'p', ']': return lambda x: x // 10
		case _:                            raise ValueError(f'Unknown button: {buttonDefinition}')

def getSumOfReachableNumbers(buttons: list[Callable[[int], int]]) -> int:
	reachableNumbers, newNumbers = {0}, {0}

	while newNumbers:
		newNumbers = {
			nextNumber
			for number in newNumbers
			for button in buttons
			if (nextNumber := button(number)) < 10_000
		} - reachableNumbers
		reachableNumbers |= newNumbers

	return sum(reachableNumbers)


if __name__ == '__main__':
	buttons = list(map(parseButton, input().split()))

	print(getSumOfReachableNumbers(buttons))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

def calculateFewestNumberOfInstructions(barcode: str) -> int:
	for length in range(1, len(barcode)):
		if all(len(set(barcode[idx::length]) - {'?'}) <= 1 for idx in range(length)):
			return length

	return len(barcode)


if __name__ == '__main__':
	barcodes = [line.strip() for line in sys.stdin.readlines()]

	print(sum(map(calculateFewestNumberOfInstructions, barcodes)))

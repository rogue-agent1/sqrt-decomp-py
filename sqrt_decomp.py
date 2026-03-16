#!/usr/bin/env python3
"""Square root decomposition — range sum with point updates in O(sqrt n)."""
import math

class SqrtDecomp:
    def __init__(self, arr):
        self.a = list(arr); self.n = len(arr)
        self.block = max(1, int(math.sqrt(self.n)))
        self.nb = (self.n + self.block - 1) // self.block
        self.blocks = [0] * self.nb
        for i, v in enumerate(arr): self.blocks[i // self.block] += v
    def update(self, i, val):
        self.blocks[i // self.block] += val - self.a[i]; self.a[i] = val
    def query(self, l, r):
        s = 0; bl, br = l // self.block, r // self.block
        if bl == br:
            return sum(self.a[l:r+1])
        s += sum(self.a[l:(bl+1)*self.block])
        for b in range(bl+1, br): s += self.blocks[b]
        s += sum(self.a[br*self.block:r+1])
        return s

def main():
    sq = SqrtDecomp([1,2,3,4,5,6,7,8,9])
    print(f"Sum [2,6] = {sq.query(2,6)}")
    sq.update(4, 10)
    print(f"Sum [2,6] after update = {sq.query(2,6)}")

if __name__ == "__main__": main()

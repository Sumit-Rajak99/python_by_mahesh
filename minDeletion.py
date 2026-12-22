from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        freq = Counter(s)

        frequencies = sorted(freq.values())

        extra = len(frequencies) - k

        deletions = 0

        for i in range(extra):
            deletions += frequencies[i]

        return deletions
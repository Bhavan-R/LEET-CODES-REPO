from collections import Counter
from fractions import gcd


class Solution(object):
    def minAnagramLength(self, s):
        n = len(s)
        g = reduce(gcd, Counter(s).values())
        min_len = n // g
        arr = [ord(c) - 97 for c in s]

        for length in range(min_len, n, min_len):
            if n % length == 0:
                target = [0] * 26
                for i in range(length):
                    target[arr[i]] += 1

                ok = True
                for start in range(length, n, length):
                    curr = [0] * 26
                    for i in range(start, start + length):
                        curr[arr[i]] += 1
                    if curr != target:
                        ok = False
                        break
                if ok:
                    return length
        return n

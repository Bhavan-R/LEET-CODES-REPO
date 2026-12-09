class Solution(object):
    def countPoints(self, s):
        d = {str(i): set() for i in range(10)}
        for i in range(0, len(s), 2):
            d[s[i + 1]].add(s[i])
        return sum(1 for v in d.values() if len(v) == 3)

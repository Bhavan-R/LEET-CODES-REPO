class Solution(object):
    def maximizeSquareArea(self, a, b, c, d):
        c = sorted(c + [1, a])
        d = sorted(d + [1, b])
        e = set()
        for f in range(len(c)):
            for g in range(f + 1, len(c)):
                e.add(c[g] - c[f])
        h = -1
        for f in range(len(d)):
            for g in range(f + 1, len(d)):
                i = d[g] - d[f]
                if i in e and i > h:
                    h = i
        if h == -1:
            return -1
        return (h * h) % (10**9 + 7)

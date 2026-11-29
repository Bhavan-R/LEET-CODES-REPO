class Solution(object):
    def maxRevenue(self, positions, revenue, gap, boost):
        n = len(positions)
        p = [0] * (n + 1)
        s = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < i and positions[i] - positions[j] >= gap:
                j += 1
            p[i + 1] = max(p[i], p[j]+ revenue[i])
        k = n
        for i in range(n - 1, -1, -1):
            while k - 1 > i and positions[k - 1] - positions[i] >= gap:
                k -= 1
            s[i] = max(s[i + 1], s[k] + revenue[i])
        r = p[n]
        a = 0
        b = 0
        for i in range(n):
            while a < i and positions[i] - positions[a] >= 2 * gap:
                a += 1
            if b <= i:
                b = i + 1
            while b < n and positions[b] - positions[i] < 2 * gap:
                b += 1
            c = p[a] + boost * revenue[i] + s[b]
            if c > r:
                r = c
        return r
        

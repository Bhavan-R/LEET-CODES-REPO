import heapq

class Solution(object):
    def sortArray(self, nums, pre, cost):
        n = len(nums)

        a = tuple(nums)
        b = tuple(range(n))

        if a == b:
            return 0

        h = [(0, a)]
        d = {a: 0}

        while h:
            c, s = heapq.heappop(h)

            if c != d[s]:
                continue

            if s == b:
                return c

            for i in range(len(pre)):
                k = pre[i]

                t = s[:k][::-1] + s[k:]
                nc = c + cost[i]

                if t not in d or nc < d[t]:
                    d[t] = nc
                    heapq.heappush(h, (nc, t))

        return -1
        

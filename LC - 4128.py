class Solution(object):
    def rangeWeightedSum(self, nums, queries):
        n = len(nums)
        a = [0] * (n + 1)
        b = [0] * (n + 1)

        def u(t, i, d):
            i += 1
            while i <= n:
                t[i] += d
                i += i & -i

        def q(t, i):
            s = 0
            i += 1
            while i > 0:
                s += t[i]
                i -= i & -i
            return s

        for i, v in enumerate(nums):
            u(a, i, v)
            u(b, i, (i + 1) * v)

        r = []
        for x in queries:
            if x[0] == 1:
                i, v = x[1], x[2]
                d = v - nums[i]
                nums[i] = v
                u(a, i, d)
                u(b, i, (i + 1) * d)
            else:
                l, h = x[1], x[2]
                s1 = q(a, h) - q(a, l - 1)
                s2 = q(b, h) - q(b, l - 1)
                r.append(s2 - l * s1)
        return r
        

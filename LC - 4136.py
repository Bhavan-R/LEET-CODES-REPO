class Solution(object):
    def minOperations(self, nums):
        p = {}
        s = {}

        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        def union(x, y):
            a = find(x)
            b = find(y)

            if a == b:
                return 0

            if s[a] < s[b]:
                a, b = b, a

            p[b] = a
            s[a] += s[b]
            return 1

        for x in nums:
            if x not in p:
                p[x] = x
                s[x] = 1

        ans = 0
        n = len(nums)

        for i in range(n // 2):
            ans += union(nums[i] , nums[n - 1 - i])

        return ans
        

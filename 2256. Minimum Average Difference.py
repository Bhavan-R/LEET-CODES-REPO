class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        t = sum(nums)
        p = 0
        m = float('inf')
        r = 0

        for i in range(n):
            p += nums[i]
            a = p // (i + 1)
            b = (t - p) // (n - i - 1) if i < n - 1 else 0
            d = abs(a - b)
            
            if d < m:
                m = d
                r = i
                
        return r

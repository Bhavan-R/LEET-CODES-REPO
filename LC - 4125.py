class Solution(object):
    def findMirrorException(self, nums):
        s = set(nums)
        for x in nums:
            r = int(str(x)[::-1])
            if r not in s:
                return x
        return -1

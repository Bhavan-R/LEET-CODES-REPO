class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {v: i for i, v in enumerate(nums)}
        for a, b in operations:
            i = pos.pop(a)
            nums[i] = b
            pos[b] = i
        return nums

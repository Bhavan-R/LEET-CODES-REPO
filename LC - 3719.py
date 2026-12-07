class Solution(object):
    def longestBalanced(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        max_len = 0

        for i in range(n):
            distinct_evens = set()
            distinct_odds = set()
            
            for j in range(i, n):
                if nums[j] % 2 == 0:
                    distinct_evens.add(nums[j])
                else:
                    distinct_odds.add(nums[j])
                
                if len(distinct_evens) == len(distinct_odds):
                    max_len = max(max_len, j - i + 1)
                    
        return max_len

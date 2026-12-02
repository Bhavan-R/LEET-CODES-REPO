class Solution(object):
    def maxBalancedSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Map (prefix_xor, even_odd_diff) -> earliest index seen
        # Base state (0, 0) occurs at virtual index -1 before the array starts
        seen = {(0, 0): -1}
        
        pxor = 0
        diff = 0
        max_len = 0
        
        for i, num in enumerate(nums):
            pxor ^= num
            diff += 1 if num % 2 == 0 else -1
            
            state = (pxor, diff)
            if state in seen:
                max_len = max(max_len, i - seen[state])
            else:
                seen[state] = i
                
        return max_len

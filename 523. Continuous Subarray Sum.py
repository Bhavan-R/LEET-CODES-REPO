class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        # Maps remainder -> earliest index where this remainder occurred
        remainder_map = {0: -1}
        prefix_sum = 0

        for i, num in enumerate(nums):
            prefix_sum += num
            remainder = prefix_sum % k

            if remainder in remainder_map:
                # Check if the subarray length is at least 2
                if i - remainder_map[remainder] >= 2:
                    return True
            else:
                # Only store the earliest index to maximize subarray length
                remainder_map[remainder] = i

        return False

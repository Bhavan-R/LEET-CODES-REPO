from collections import Counter

class Solution(object):
    def specialTriplets(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        right_counts = Counter(nums)
        left_counts = Counter()
        total_triplets = 0

        for val in nums:
            # Remove current element from right side as it becomes the middle element (j)
            right_counts[val] -= 1
            
            target = val * 2
            # Multiply valid choices for i (left) and k (right)
            total_triplets = (total_triplets + left_counts[target] * right_counts[target]) % MOD
            
            # Add current element to left side for future iterations
            left_counts[val] += 1

        return total_triplets

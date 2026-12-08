from collections import Counter

class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        counts = Counter(arr)
        occurrences = counts.values()
        return len(occurrences) == len(set(occurrences))

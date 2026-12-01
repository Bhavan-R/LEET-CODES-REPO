from collections import defaultdict

class Solution(object):
    def splitPainting(self, segments):
        diff = defaultdict(int)
        for start, end, color in segments:
            diff[start] += color
            diff[end] -= color

        points = sorted(diff.keys())
        painting = []
        curr_mix = 0

        for i in range(len(points) - 1):
            curr_mix += diff[points[i]]
            if curr_mix > 0:
                painting.append([points[i], points[i + 1], curr_mix])

        return painting

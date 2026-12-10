class Solution(object):
    def dividePlayers(self, skill):
        skill.sort()
        n = len(skill)
        t = skill[0] + skill[-1]
        c = 0
        for i in range(n // 2):
            a = skill[i]
            b = skill[n - 1 - i]
            if a + b != t:
                return -1
            c += a * b
        return c

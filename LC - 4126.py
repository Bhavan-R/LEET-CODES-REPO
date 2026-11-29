class Solution(object):
    def countValidStrings(self, n, k):
        MOD = 10**9 + 7
        return (pow(26, k, MOD) * pow(25, n - k, MOD)) %  MOD

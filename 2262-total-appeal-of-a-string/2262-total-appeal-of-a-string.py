class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)

        lastSeen = [-1] * 26
        total = 0

        for i in range(n):
            char = ord(s[i]) - ord('a')

            total += (i - lastSeen[char]) * (n - i)

            lastSeen[char] = i

        return total
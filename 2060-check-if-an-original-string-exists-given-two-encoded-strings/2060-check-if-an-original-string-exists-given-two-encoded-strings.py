from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):

            if i == n1 and j == n2:
                return diff == 0

            # Expand numbers in s1
            if i < n1 and s1[i].isdigit():
                num = 0

                for k in range(i, min(i + 3, n1)):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])

                    if dfs(k + 1, j, diff + num):
                        return True

            # Expand numbers in s2
            if j < n2 and s2[j].isdigit():
                num = 0

                for k in range(j, min(j + 3, n2)):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])

                    if dfs(i, k + 1, diff - num):
                        return True

            # Match characters
            if diff == 0 and i < n1 and j < n2:
                if s1[i] == s2[j]:
                    if dfs(i + 1, j + 1, diff):
                        return True

            # Consume extra characters from s2
            if diff > 0 and j < n2 and not s2[j].isdigit():
                if dfs(i, j + 1, diff - 1):
                    return True

            # Consume extra characters from s1
            if diff < 0 and i < n1 and not s1[i].isdigit():
                if dfs(i + 1, j, diff + 1):
                    return True

            return False

        return dfs(0, 0, 0)
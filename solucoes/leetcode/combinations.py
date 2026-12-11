# LeetCode - Combinations
# https://leetcode.com/problems/combinations/
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        aux = []
        ans = []
        def bt(j):
            if len(aux) == k:
                ans.append(aux.copy())
                return
            for i in range(j, n + 1):
                aux.append(i)
                bt(i + 1)
                aux.pop()

        bt(1)
        return ans

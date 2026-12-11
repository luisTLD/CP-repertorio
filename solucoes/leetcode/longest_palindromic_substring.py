# LeetCode - Longest Palindromic Substring
# https://leetcode.com/problems/longest-palindromic-substring/
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        ans = (1, 0)
        dp = [[False] * n for _ in range(n + 1)]

        for j in range(n):
            dp[0][j] = dp[1][j] = True

        for i in range(2, n + 1):
            for j in range(i, n + 1):
                if s[j - i] == s[j - 1] and dp[i - 2][j - i + 1]:
                    dp[i][j - i] = True
                    ans = (i, j - i)

        i, j = ans
        return s[j:j + i]

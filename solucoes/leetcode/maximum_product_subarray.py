# LeetCode - Maximum Product Subarray
# https://leetcode.com/problems/maximum-product-subarray/
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        dp = [[1, 1] for _ in range(len(nums) + 1)]
        ans = nums[0]

        for i in range(len(nums)):
            if nums[i] == 0:
                dp[i][0] = dp[i][1] = 0
                ans = max(ans, dp[i][0])
                continue

            last_p, last_n = dp[i - 1][0], dp[i - 1][1]
            if last_p == 0: last_p = 1
            if last_n == 0: last_n = 1

            new_p = last_p * nums[i]
            new_n = last_n * nums[i]

            dp[i][0] = max(new_p, new_n)
            dp[i][1] = min(new_p, new_n)

            ans = max(ans, dp[i][0])
            if dp[i][0] < 0: dp[i][0] = 0

        return ans

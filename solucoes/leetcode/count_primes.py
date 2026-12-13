# LeetCode - Count Primes
# https://leetcode.com/problems/count-primes/
class Solution:
    def countPrimes(self, n: int) -> int:
        def crivo(n):
            p = bytearray([1]) * (n + 1)
            p[0] = 0
            if n >= 1:
                p[1] = 0

            for i in range(2, int(n ** 0.5) + 1):
                if p[i]:
                    p[i * i::i] = bytearray(
                        len(range(i * i, n + 1, i))
                    )
            return p

        if n <= 2:
            return 0

        p = crivo(n - 1)
        ans = 0

        for i in range(n):
            if p[i]:
                ans += 1

        return ans

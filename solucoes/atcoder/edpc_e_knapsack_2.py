# AtCoder EDPC E - Knapsack 2
# https://atcoder.jp/contests/dp/tasks/dp_e
import sys

def main():
    INF = 10**18
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, w = ni(), ni()
    itens = [(-1, -1)]
    for _ in range(n): itens.append((ni(), ni()))

    dp = [[INF] * 100001 for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(1, n + 1):
        wi, v = itens[i]
        for j in range(100001):
            dp[i][j] = dp[i - 1][j]
            if j >= v:
                dp[i][j] = min(dp[i][j], dp[i - 1][j - v] + wi)

    for i in range(100000, -1, -1):
        if dp[-1][i] <= w: out.append(i); break

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

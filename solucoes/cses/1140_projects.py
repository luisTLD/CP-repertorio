# CSES 1140 - Projects
# https://cses.fi/problemset/task/1140
import sys
import bisect

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n = ni()

    proj = [[0, 0, 0]]
    for _ in range(n):
        proj.append([ni(), ni(), ni()])

    proj.sort(key=lambda x: x[1])
    ends = []
    for _, ei, _ in proj:
        ends.append(ei)

    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        pos = bisect.bisect_left(ends, proj[i][0])
        dp[i] = max(dp[i - 1], dp[pos - 1] + proj[i][2])

    out.append(dp[-1])
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

# AtCoder ABC403 D - Forbidden Difference
# https://atcoder.jp/contests/abc403/tasks/abc403_d
import sys

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, d = ni(), ni()
    a = [ni() for _ in range(n)]

    freq = {}
    for ai in a:
        if ai not in freq: freq[ai] = 0
        freq[ai] += 1

    ans = 0
    if d == 0:
        for x in freq:
            if freq[x] > 1:
                ans += freq[x] - 1
    else:
        lines = []
        for x in freq:
            if x - d not in freq:
                line = []
                while x in freq:
                    line.append(freq[x])
                    x += d
                lines.append(line)

        for line in lines:
            dp = [0, 0] + [0] * len(line)
            for i in range(len(line)):
                dp[i + 2] = max(dp[i + 1], dp[i] + line[i])
            ans += sum(line) - dp[-1]

    sys.stdout.write(str(ans) + "\n")
main()

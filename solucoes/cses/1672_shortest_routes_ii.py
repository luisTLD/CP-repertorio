# CSES 1672 - Shortest Routes II
# https://cses.fi/problemset/task/1672
import sys

def main():
    INF = 10**18
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, m, q = ni(), ni(), ni()
    d = [[INF] * n for _ in range(n)]
    for i in range(n): d[i][i] = 0
    for _ in range(m):
        u, v, w = ni() - 1, ni() - 1, ni()
        if w < d[u][v]:
            d[u][v] = w
            d[v][u] = w

    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = dk[i]
            if dik == INF: continue
            di = d[i]
            for j in range(i + 1, n):
                t = dik + dk[j]
                if t < di[j]:
                    di[j] = t
                    d[j][i] = t

    for _ in range(q):
        ans = d[ni() - 1][ni() - 1]
        out.append(ans if ans != INF else -1)

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

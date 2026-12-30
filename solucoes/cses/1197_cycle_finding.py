# CSES 1197 - Cycle Finding
# https://cses.fi/problemset/task/1197
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, m = ni(), ni()
    arestas = []
    for _ in range(m):
        u, v, w = ni(), ni(), ni()
        arestas.append((u, v, w))

    cycle = False
    pai = [-1] * (n + 1)
    x = -1
    d = [0] * (n + 1)
    for _ in range(n - 1):
        for u, v, w in arestas:
            if d[u] + w < d[v]:
                d[v] = d[u] + w
                pai[v] = u
    for u, v, w in arestas:
        if d[u] + w < d[v]: pai[v] = u; cycle = True; x = u

    out.append("NO")
    if cycle:
        for _ in range(n):
            x = pai[x]

        s = x; using = [s]; x = pai[x]
        while x != s:
            using.append(x)
            x = pai[x]

        using.append(s)
        using.reverse()
        out[0] = "YES"
        out.append(" ".join(map(str, using)))

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

# AtCoder ABC282 E - Choose Two and Eat One
# https://atcoder.jp/contests/abc282/tasks/abc282_e
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    class DSU:
        def __init__(s, n):
            s.p = list(range(n)); s.sz = [1] * n
        def find(s, x):
            r = x
            while s.p[r] != r: r = s.p[r]
            while s.p[x] != r: s.p[x], x = r, s.p[x]
            return r
        def union(s, a, b):
            a, b = s.find(a), s.find(b)
            if a == b: return False
            if s.sz[a] < s.sz[b]: a, b = b, a
            s.p[b] = a; s.sz[a] += s.sz[b]
            return True

    n, m = ni(), ni()
    a = [ni() for _ in range(n)]

    adj = [[] for _ in range(n)]
    arestas = []
    for u in range(n):
        for v in range(u + 1, n):
            w = (pow(a[u], a[v], m) + pow(a[v], a[u], m)) % m

            adj[u].append(w)
            adj[v].append(w)
            arestas.append((u, v, w))

    arestas.sort(key=lambda e: e[2], reverse=True)

    d = DSU(n)
    ans = qtd = 0
    for u, v, w in arestas:
        if d.find(u) != d.find(v):
            d.union(u, v)
            ans += w
            qtd += 1
        if qtd == n - 1:
            break

    out.append(ans)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

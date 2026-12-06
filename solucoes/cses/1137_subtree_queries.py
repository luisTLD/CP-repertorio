# CSES 1137 - Subtree Queries
# https://cses.fi/problemset/task/1137
import sys

def main():
    out = []

    class Fenwick:
        def __init__(s, n, a=None):
            s.n = n; s.t = [0] * (n + 1)
            if a:
                for i in range(1, n + 1):
                    s.t[i] += a[i - 1]
                    j = i + (i & -i)
                    if j <= n: s.t[j] += s.t[i]
        def update(s, i, v):
            while i <= s.n:
                s.t[i] += v; i += i & -i
        def prefixo(s, i):
            r = 0
            while i > 0:
                r += s.t[i]; i -= i & -i
            return r
        def query(s, l, r):
            return s.prefixo(r) - s.prefixo(l - 1)

    def dfs_ordem(adj, s):
        pai = [-1] * len(adj); vis = [False] * len(adj); ordem = []; st = [s]; vis[s] = True
        while st:
            u = st.pop(); ordem.append(u)
            for v in adj[u]:
                if not vis[v]:
                    vis[v] = True; pai[v] = u; st.append(v)
        return ordem, pai

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, q = ni(), ni()
    w = [0] + [ni() for _ in range(n)]

    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u, v = ni(), ni()
        adj[u].append(v)
        adj[v].append(u)

    ordem, pai = dfs_ordem(adj, 1)

    pos = [0] * (n + 1)
    for i, v in enumerate(ordem): pos[v] = i

    ws = [0] * (n + 1)
    for i, u in enumerate(pos): ws[u] = w[i]

    sz = [1] * (n + 1)
    for u in reversed(ordem):
        if pai[u] != -1: sz[pai[u]] += sz[u]

    f = Fenwick(len(ws) - 1, ws)

    for _ in range(q):
        if ni() == 2:
            u = ni()
            out.append(f.prefixo(pos[u] + sz[u]) - f.prefixo(pos[u]))
        else:
            s, x = ni(), ni()

            dif = x - w[s]
            f.update(pos[s] + 1, dif)
            w[s] = x

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

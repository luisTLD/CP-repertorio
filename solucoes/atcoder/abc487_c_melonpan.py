# AtCoder ABC487 C - Melonpan
# https://atcoder.jp/contests/abc487/tasks/abc487_c
import sys
from collections import deque

def main():
    def get_v(mat, pos):
        sz = len(mat)
        v = []
        i, j = pos

        if i - 1 >= 0: v.append((i - 1) * sz + j)
        if i + 1 < sz: v.append((i + 1) * sz + j)
        if j - 1 >= 0: v.append(i * sz + j - 1)
        if j + 1 < sz: v.append(i * sz + j + 1)

        return v

    def bfs(adj, s):
        d = [-1] * len(adj)
        d[s] = 0
        q = deque([s])

        while q:
            u = q.popleft()

            for v in adj[u]:
                if d[v] == -1:
                    d[v] = d[u] + 1
                    q.append(v)

        return d

    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n = ni()
    mat = [[ni() for _ in range(n)] for _ in range(n)]

    sz = n * n
    adj = [[] for _ in range(sz)]

    q = deque([(0, True)]); visited = set(); visited.add(0)
    while q:
        pos, estate = q.popleft()
        i, j = pos // n, pos % n

        v = get_v(mat, (pos // n, pos % n))
        for vi in v:
            if vi not in visited:
                x, y = vi // n, vi % n
                if estate is True and mat[x][y] < mat[i][j]:
                    adj[pos].append(vi)
                    q.append([vi, not estate])
                    visited.add(vi)
                if estate is False and mat[x][y] > mat[i][j]:
                    adj[pos].append(vi)
                    q.append([vi, not estate])
                    visited.add(vi)

    d = bfs(adj, 0)
    ans = -1
    if d[sz - 1] != -1: ans = d[sz - 1] + 1
    out.append(ans)

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

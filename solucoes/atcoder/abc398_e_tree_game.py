# AtCoder ABC398 E - Tree Game
# https://atcoder.jp/contests/abc398/tasks/abc398_e
from collections import deque

def main():
    n = int(input())

    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u, v = map(int, input().split())
        adj[u].append(v)
        adj[v].append(u)

    cor = [-1] * (n + 1)
    cor[1] = 0
    fila = deque([1])
    while fila:
        u = fila.popleft()
        for v in adj[u]:
            if cor[v] == -1:
                cor[v] = 1 - cor[u]
                fila.append(v)

    a = cor.count(0)
    b = cor.count(1)
    t = a * b
    j = t - (n - 1)

    eu = True
    if j % 2 == 1:
        print("First", flush=True)
    else:
        print("Second", flush=True); eu = False

    while True:
        if eu:
            encontrou = False
            for u in range(1, n + 1):
                for v in range(u + 1, n + 1):
                    if cor[u] != cor[v] and v not in adj[u]:
                        adj[u].append(v)
                        adj[v].append(u)
                        print(u, v, flush=True)
                        encontrou = True
                        break
                if encontrou:
                    break
        x, y = map(int, input().split())
        if x == -1 and y == -1:
            return
        adj[x].append(y)
        adj[y].append(x)
        eu = True
main()

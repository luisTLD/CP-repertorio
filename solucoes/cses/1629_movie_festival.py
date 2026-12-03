# CSES 1629 - Movie Festival
# https://cses.fi/problemset/task/1629
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n = ni()
    m = [(ni(), ni()) for _ in range(n)]

    m.sort(key=lambda x: x[1])
    ans = 0
    last_end = 0
    for s, e in m:
        if s >= last_end:
            last_end = e
            ans += 1

    out.append(ans)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

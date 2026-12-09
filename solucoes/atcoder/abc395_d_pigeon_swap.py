# AtCoder ABC395 D - Pigeon Swap
# https://atcoder.jp/contests/abc395/tasks/abc395_d
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    m, q = ni(), ni()

    p = list(range(m + 2))
    n = list(range(m + 2))
    r = list(range(m + 2))

    for _ in range(q):
        qi = ni()
        if qi == 1:
            a, b = ni(), ni()
            p[a] = n[b]
        if qi == 2:
            a, b = ni(), ni()
            r[n[a]], r[n[b]] = r[n[b]], r[n[a]]
            n[a], n[b] = n[b], n[a]
        if qi == 3:
            a = ni()
            out.append(r[p[a]])

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

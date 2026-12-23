# CSES 1750 - Planets Queries I
# https://cses.fi/problemset/task/1750
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, q = ni(), ni()
    bl = [[0] * (n + 1) for _ in range(30)]

    for j in range(1, n + 1): bl[0][j] = ni()

    for i in range(1, 30):
        for j in range(1, n + 1):
            bl[i][j] = bl[i - 1][bl[i - 1][j]]

    for _ in range(q):
        x, k = ni(), ni()

        xi = x
        while k > 0:
            jump = k.bit_length() - 1
            xi = bl[jump][xi]
            k -= 2**jump
        out.append(xi)

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

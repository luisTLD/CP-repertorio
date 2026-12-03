# CSES 1640 - Sum of Two Values
# https://cses.fi/problemset/task/1640
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, x = data[0], data[1]

    a = sorted((v, i) for i, v in enumerate(data[2:], 1))

    l, r = 0, n - 1

    while l < r:
        s = a[l][0] + a[r][0]

        if s == x:
            sys.stdout.write(f"{a[l][1]} {a[r][1]}\n")
            return
        elif s < x:
            l += 1
        else:
            r -= 1

    sys.stdout.write("IMPOSSIBLE\n")

main()

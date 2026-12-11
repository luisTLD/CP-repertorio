# CSES 1619 - Restaurant Customers
# https://cses.fi/problemset/task/1619
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n = ni()
    ent = []
    sai = []
    for i in range(n):
        ent.append(ni())
        sai.append(ni())

    ent.sort()
    sai.sort()

    c = ans = j = 0
    for x in ent:
        while sai[j] < x:
            j += 1
            c -= 1
        c += 1
        if c > ans: ans = c

    out.append(ans)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

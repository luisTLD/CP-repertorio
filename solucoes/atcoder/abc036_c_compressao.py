# AtCoder ABC036 C - 座圧
# https://atcoder.jp/contests/abc036/tasks/abc036_c
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n = ni()
    l = [ni() for _ in range(n)]

    s = sorted(set(l))
    d = {}
    for i in range(len(s)):
        d[s[i]] = i

    for li in l: out.append(d[li])

    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

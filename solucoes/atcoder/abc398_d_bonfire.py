# AtCoder ABC398 D - Bonfire
# https://atcoder.jp/contests/abc398/tasks/abc398_d
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))
    ns = lambda: next(it).decode()

    n, r, c = ni(), ni(), ni()
    s = ns()

    d = {
        "N": (-1, 0),
        "S": (1, 0),
        "W": (0, -1),
        "E": (0, 1)
    }

    pos = [0, 0]
    seen = {(0, 0)}

    for si in s:
        i, j = d[si]

        pos[0] += i
        pos[1] += j

        seen.add((pos[0], pos[1]))

        if (pos[0] - r, pos[1] - c) in seen:
            out.append('1')
        else:
            out.append('0')

    sys.stdout.write("".join(out) + "\n")
main()

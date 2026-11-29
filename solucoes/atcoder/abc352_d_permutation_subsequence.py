# AtCoder ABC352 D - Permutation Subsequence
# https://atcoder.jp/contests/abc352/tasks/abc352_d
import sys
from collections import deque

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))

    n, k = ni(), ni()
    a = [ni() for _ in range(n)]

    idx = sorted(range(len(a)), key=lambda i: a[i])
    qmin = deque([(0, float('inf'))])
    qmax = deque([(0, -float('inf'))])

    def add_mindeq(deq, info):
        if info[1] <= deq[0][1]: deq = deque([info])
        else:
            while info[1] <= deq[-1][1]: deq.pop()
            deq.append(info)
        return deq

    def add_maxdeq(deq, info):
        if info[1] >= deq[0][1]: deq = deque([info])
        else:
            while info[1] >= deq[-1][1]: deq.pop()
            deq.append(info)
        return deq

    def get_deq(deq, i):
        while deq[0][0] < i: deq.popleft()
        return deq[0][1]

    ans = float('inf')
    for i in range(n):
        qmin = add_mindeq(qmin, (i, idx[i]))
        qmax = add_maxdeq(qmax, (i, idx[i]))

        if i >= k-1:
            ans = min(ans, get_deq(qmax, i - k + 1) - get_deq(qmin, i - k + 1))

    out.append(ans)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

# AtCoder ABC398 F - ABCBA
# https://atcoder.jp/contests/abc398/tasks/abc398_f
import sys
import random

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ns = lambda: next(it).decode()

    MOD = 10**9 + 7
    B = random.randint(1000, MOD - 1)

    s = ns()
    n = len(s)

    pw = [1] * (n + 1)
    for i in range(1, n + 1): pw[i] = pw[i - 1] * B % MOD

    pref = [0] * (n + 1)
    suf = [0] * (n + 1)

    for i in range(n):
        pref[i + 1] = (pref[i] + pw[i] * ord(s[i])) % MOD
    for i in range(n, 0, -1):
        suf[i - 1] = (suf[i] + pw[n - i] * ord(s[i - 1])) % MOD

    ans = n
    for i in range(n):
        if (pref[n] - pref[i]) % MOD == suf[i] * pw[i] % MOD:
            if s[i:] == s[i:][::-1]:
                ans = i
                break

    sys.stdout.write(s[:i] + s[i:] + s[:i][::-1] + "\n")
main()

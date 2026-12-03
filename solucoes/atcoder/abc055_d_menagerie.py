# AtCoder ABC055 D - Menagerie
# https://atcoder.jp/contests/abc055/tasks/arc069_b
import sys

def main():
    out = []

    data = sys.stdin.buffer.read().split()
    it = iter(data)
    ni = lambda: int(next(it))
    ns = lambda: next(it).decode()

    n = ni()
    s = ns()

    tries = ['SS', 'WW', 'SW', 'WS']

    for i in range(4):
        for j in range(1, n - 1):
            x = ''
            if tries[i][j - 1] == 'S' and tries[i][j] == "S": x = 'S' if s[j] == 'o' else 'W'
            elif tries[i][j - 1] == 'W' and tries[i][j] == "W": x = 'S' if s[j] == 'o' else 'W'
            elif tries[i][j - 1] == 'S' and tries[i][j] == "W": x = 'W' if s[j] == 'o' else 'S'
            elif tries[i][j - 1] == 'W' and tries[i][j] == "S": x = 'W' if s[j] == 'o' else 'S'
            tries[i] += x

    ans = -1
    for i in range(4):
        for j in range(n - 1, n + 1):
            x = ''
            if tries[i][(j - 1) % n] == 'S' and tries[i][j % n] == "S": x = 'S' if s[j % n] == 'o' else 'W'
            elif tries[i][(j - 1) % n] == 'W' and tries[i][j % n] == "W": x = 'S' if s[j % n] == 'o' else 'W'
            elif tries[i][(j - 1) % n] == 'S' and tries[i][j % n] == "W": x = 'W' if s[j % n] == 'o' else 'S'
            elif tries[i][(j - 1) % n] == 'W' and tries[i][j % n] == "S": x = 'W' if s[j % n] == 'o' else 'S'
            if tries[i][(j + 1) % n] != x:
                break
        else:
            ans = tries[i]
            break

    out.append(ans)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
main()

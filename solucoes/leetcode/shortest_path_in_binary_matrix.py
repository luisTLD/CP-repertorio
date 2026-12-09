# LeetCode - Shortest Path in Binary Matrix
# https://leetcode.com/problems/shortest-path-in-binary-matrix/
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        def bfs(mat, s):
            si, sj = s[0], s[1]
            if mat[si][sj] == 1: return [[-1]]
            b = [[-1] * len(mat) for _ in range(len(mat))]; b[si][sj] = 1
            v = set(); v.add((si, sj)); d = deque([(si, sj)])
            adj = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]
            while d:
                ui, uj = d.popleft()
                for x, y in adj:
                    vi, vj = ui + x, uj + y
                    if (vi, vj) not in v and (vi >= 0 and vi < len(grid) and vj >= 0 and vj < len(grid)) and mat[vi][vj] == 0:
                        d.append((vi, vj))
                        v.add((vi, vj))
                        b[vi][vj] = b[ui][uj] + 1
            return b
        return bfs(grid, (0, 0))[-1][-1]

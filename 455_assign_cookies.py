class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g, s = sorted(g), sorted(s)
        i, j = 0, 0
        res = 0
        while i != len(g) and j != len(s):
            if g[i] <= s[j]:
                res += 1
                i, j = i + 1, j + 1
            else:
                j += 1
        return res
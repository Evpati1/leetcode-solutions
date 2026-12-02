class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = []
        dct = {}
        j = 1
        for i in strs:
            srti = tuple(sorted(i))
            if dct.get(srti, None):
                res[dct[srti]-1].append(i)
            else:
                dct[srti] = j
                res.append([i])
                j += 1
        return res
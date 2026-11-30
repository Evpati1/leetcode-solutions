class Solution:
    def firstUniqChar(self, s: str) -> int:      
        unique = {}
        chars = {}
        for i in range(len(s)):
            chars[s[i]] = chars.get(s[i], 0) + 1
            if chars[s[i]] == 1:
                unique[s[i]] = i
            elif s[i] in unique:
                unique.pop(s[i])
        return next(iter(unique.values()), -1)
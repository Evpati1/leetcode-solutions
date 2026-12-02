class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        dct = {}
        s = s.split()
        used_words = set()
        if len(pattern) != len(s): return False
        for i in range(len(pattern)):
            if (dct.get(pattern[i], None) and dct[pattern[i]] != s[i]) or (pattern[i] not in dct and s[i] in used_words):
                return False           
            dct[pattern[i]] = s[i]
            used_words.add(s[i])
        return True
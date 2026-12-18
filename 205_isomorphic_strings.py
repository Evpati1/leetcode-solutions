class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def check(s, t):
            uniq = {}
            used_els = set()
            for i in range(len(s)):
                if (not uniq.get(s[i]) and t[i] in used_els) or (uniq.get(s[i]) and uniq[s[i]] != t[i]): return False
                elif not uniq.get(s[i]): 
                    uniq[s[i]] = t[i]
                    used_els.add(t[i])
            return True
        return check(s, t)
        
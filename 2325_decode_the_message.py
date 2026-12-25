class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        alph = 'abcdefghijklmnopqrstuvwxyz'
        dct = {}
        j = -1
        for i in key:
            if len(dct) == 26: break
            if not dct.get(i) and i != ' ': 
                j += 1
                dct[i] = alph[j]
        
        new_mes = ''
        for i in message:
            if i == ' ': 
                new_mes += ' '
                continue
            new_mes += dct[i]
        
        return new_mes
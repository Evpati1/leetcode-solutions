class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts, counts1 = {}, {}
        mx = 0
        for el in nums: 
            counts[el] = counts.get(el, 0) + 1
            if counts[el] > mx: mx = counts[el]
        
        for key, obj in counts.items():
            counts1.setdefault(obj, []).append(key)

        result = []
        while k != 0:
            for i in counts1.get(mx, []):
                result.append(i)
                k -= 1
                if k == 0: break
            mx -= 1      
        return result
                         
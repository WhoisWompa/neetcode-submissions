class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)
        ref = ord("a")
        for s in strs:
            chars = [0]*26
            for i in s:
                chars[ord(i)-ref]+=1

            res[tuple(chars)].append(s)
        
        arr = [ana for _, ana in res.items()]

        return arr
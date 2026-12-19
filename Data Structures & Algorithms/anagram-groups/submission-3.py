class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        ref = ord("a")
        for s in strs:
            ana = [0]*26
            for l in s:
                pos = ord(l)-ref
                ana[pos]+=1
            
            groups[tuple(ana)].append(s)
        res = []
        for v in groups.values():
            res.append(v)

        return res
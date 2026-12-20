class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grps = defaultdict(list)
        for s in strs:
            chrs = [0]*26
            ref = ord("a")
            for l in s:
                pos = ord(l)-ref
                chrs[pos]+=1
            grps[tuple(chrs)].append(s)

        arr = []
        for ana,grp in grps.items():
            arr.append(grp)

        return arr
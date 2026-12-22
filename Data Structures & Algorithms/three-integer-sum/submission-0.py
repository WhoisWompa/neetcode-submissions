class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hmap = defaultdict(set)
        res = set()
        for i in range(len(nums)):
            target = -nums[i]
            for k1,v1 in hmap.items():
                r_target = target-k1
                if r_target==k1 and len(v1)>=2:
                    p = [nums[i],k1,k1]
                    p.sort()
                    j = tuple(p)
                    if j not in res:
                        res.add(j)
                
                elif r_target!=k1:
                    if r_target in hmap:
                        p = [nums[i],k1,r_target]
                        p.sort()
                        j = tuple(p)
                        if j not in res:
                            res.add(j)

            hmap[nums[i]].add(i)
        
        final = [list(k) for k in res]
        return final
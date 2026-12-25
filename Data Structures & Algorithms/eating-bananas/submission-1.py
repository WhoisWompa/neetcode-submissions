class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort(reverse=True)
        res = piles[0]
        l,r = 1,res
        while l<=r:
            m = (l+r)//2
            target = h
            for p in piles:
                target-=math.ceil(p/m)
                if target<0:
                    break
            if target<0:
                l=m+1
            elif target>=0:
                res = m
                r=m-1
                
        return res
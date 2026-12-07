class Solution:
    import heapq
    def lastStoneWeight(self, stones: List[int]) -> int:
        n = len(stones)
        res = 0
        for i in range(n):
            stones[i] = -stones[i]
            heapq.heapify(stones)
        while stones:
            if len(stones)==1:
                res = -heapq.heappop(stones)
                return res

            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones)
            z = x-y
            if z!=0:
                heapq.heappush(stones,-abs(z))
        return res
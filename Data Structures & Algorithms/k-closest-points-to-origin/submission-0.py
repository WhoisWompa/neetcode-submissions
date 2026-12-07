class Solution:
    import math
    import heapq
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        prioq = []
        output = []
        for i in points:
            dis = math.sqrt((i[0]**2) + (i[1]**2))
            prioq.append((dis,i))
        heapq.heapify(prioq)
        while k!=0:
            minn = heapq.heappop(prioq)
            output.append(minn[1])
            k-=1
        return output

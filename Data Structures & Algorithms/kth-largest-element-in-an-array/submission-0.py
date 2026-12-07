class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        import heapq
        n = len(nums)
        res = None
        for i in range(n):
            nums[i] = -nums[i]
        
        heapq.heapify(nums)
        while k!=0:
            res = -heapq.heappop(nums)
            k-=1
        
        return res
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        
        target = total // 2
        n = len(nums)

        # T[i][w]: can we make sum w using first i+1 numbers?
        T = [[False] * (target + 1) for _ in range(n)]
        
        # Base case: sum 0 is always achievable
        for i in range(n):
            T[i][0] = True
        
        # First row: only nums[0] can be used
        if nums[0] <= target:
            T[0][nums[0]] = True
        
        for i in range(1, n):
            for w in range(1, target + 1):
                if nums[i] > w:
                    T[i][w] = T[i-1][w]
                else:
                    T[i][w] = T[i-1][w] or T[i-1][w - nums[i]]

        return T[n-1][target]
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target not in set(nums):
            return -1

        l,r = 0,len(nums)
        while True:
            m = (l+r)//2

            if nums[m]==target:
                return m
            else:
                if target>nums[m]:
                    l=m+1
                
                elif target<nums[m]:
                    r=m-1
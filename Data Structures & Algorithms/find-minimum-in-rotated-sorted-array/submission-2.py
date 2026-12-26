class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]

        l,r = 0,len(nums)-1
        while l<=r:
            m = (l+r)//2
            if nums[m]>nums[r]:
                l=m+1

            else:
                if nums[m-1]>nums[m]:
                    return nums[m]
                
                elif nums[m-1]<nums[m]:
                    r=m-1
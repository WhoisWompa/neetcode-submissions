class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        i = 2
        n = len(nums)
        total_list = [nums[0]]
        if nums[1]>nums[0]:
            total_list.append(nums[1])
        else:
            total_list.append(nums[0])
        while i<n:
            total_list.append(max(total_list[:i-1])+nums[i])
            i+=1
        return max(total_list)
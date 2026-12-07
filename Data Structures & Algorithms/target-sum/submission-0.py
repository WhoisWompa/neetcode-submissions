class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        i=0
        counter = [0]
        while i<len(nums):
            new_counter = []
            for k in range(len(counter)):
                cur_total = [counter[k]+nums[i],counter[k]-nums[i]]
                new_counter.extend(cur_total)
            counter = new_counter
            i+=1
        return counter.count(target)
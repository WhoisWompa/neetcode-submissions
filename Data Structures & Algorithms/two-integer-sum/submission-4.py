class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for j in range(len(nums)):
            r = target-nums[j]
            if r in seen:
                return [seen[r],j]

            seen[nums[j]]=j


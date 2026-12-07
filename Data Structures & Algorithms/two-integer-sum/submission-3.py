class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = []

        for i in range(len(nums)):
            d = target-nums[i]
            if d in seen:
                return [seen.index(d),i]
            seen.append(nums[i])
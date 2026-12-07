class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            d[i] = nums[i]
        for key1,val1 in d.items():
            for key2,val2 in d.items():
                if val1+val2==target and key1!=key2:
                    return [key1,key2]
        return []
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_table = {}
        for i in nums:
            if i in hash_table:
                return True
            hash_table[i] = i
        return False
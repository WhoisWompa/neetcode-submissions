class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2!=0:
            return False
        new_nums = sorted(nums)
        target = sum(nums)/2
        total = [0]
        i=0
        while i<len(nums):
            next_number = nums[i]
            new_lis = []
            i+=1
            for k in range(len(total)):
                num = next_number + total[k]
                new_lis.append(num)
            
            if target in new_lis:
                return True
            total.extend(new_lis)

        return False
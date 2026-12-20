class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_pos = []
        m = 1
        res = [0]*len(nums)
        for i in range(len(nums)):
            if nums[i]==0:
                zero_pos.append(i)
                if len(zero_pos)==2:
                    return res
                continue
            m*=nums[i]
            

        if len(zero_pos)==1:
            pos = zero_pos[0]
            res[pos]=m
            return res

        for i in range(len(nums)):
            res[i]=int(m/nums[i])

        return res
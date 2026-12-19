class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_pos = []
        m = 1
        res = [0]*len(nums)
        for i in range(len(nums)):
            if nums[i]==0:
                zero_pos.append(i)
                if len(zero_pos)==2:
                    break
                    
                continue
            
            m*=nums[i]


        if len(zero_pos)==1:
            res[zero_pos[0]] = m

        elif len(zero_pos)==0:
            for i in range(len(nums)):
                res[i]= int(m/nums[i])
        
        return res

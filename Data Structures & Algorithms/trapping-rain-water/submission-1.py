class Solution:
    def trap(self, height: List[int]) -> int:
        for i in range(len(height)):
            if i+1==len(height):
                return 0
            
            if height[i+1]<height[i]:
                start = i
                break
        
        end = start+1
        res = 0
        collected_water = 0
        while True:
            if height[end]>=height[start]:
                res+=collected_water
                collected_water=0
                start=end
                end=start+1
                if end==len(height):
                    break
                    
            else:
                diff = height[start]-height[end]
                collected_water+=diff
                end+=1
                if end==len(height):
                    res+=self.trap(height[start:][::-1])
                    break

        return res
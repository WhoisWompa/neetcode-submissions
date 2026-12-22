class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j = 0,len(heights)-1
        m = 0
        while i<j:
            width = j-i
            height = min(heights[i],heights[j])
            area = width*height
            m = max(m,area)
            length = 1
            if heights[i]<heights[j]:
                while heights[i+length]<=heights[i] and i+length<j:
                    length+=1
                i+=length
            elif heights[i]>heights[j]:
                while heights[j-length]<=heights[j] and j-length>i:
                    length+=1
                j-=length
            
            else:
                height_to_beat = heights[i]
                while i+length<j-length and max(heights[i+length],heights[j-length])<=height_to_beat:
                    length+=1
                if i+length>=j-length:
                    return m
                
                elif heights[i+length]>heights[j-length]:
                    i+=length
                
                else:
                    j-=length
        
        return m
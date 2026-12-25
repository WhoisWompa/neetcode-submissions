class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        arr = []
        for i in matrix:
            arr.extend(i)

        if target not in set(arr):
            return False
        
        l,r = 0,len(arr)
        while True:
            m = (l+r)//2
            
            if arr[m]==target:
                return True
            
            else:
                if target>arr[m]:
                    l = m+1
                else:
                    r = m-1
        
        
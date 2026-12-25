class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if len(matrix)==1:
            if target in matrix[0]:
                return True

        top,btm = 0,len(matrix)-1
        while True:
            mid = (top+btm)//2
            if target in set(matrix[mid]):
                return True
            else:
                if matrix[top][0]<=target<matrix[mid][0]:
                    btm=mid-1
                elif matrix[mid][-1]<target<=matrix[btm][-1]:
                    top=mid+1
                else:
                    return False
            
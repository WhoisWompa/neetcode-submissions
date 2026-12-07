class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows,cols = len(matrix),len(matrix[0])
        row1 = [0 for i in range(rows)]
        col1 = [0 for i in range(cols)]
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j]==0:
                    row1[i],col1[j] = 1,1
        
        for i in range(rows):
            if row1[i]:
                for col in range(cols):
                    matrix[i][col]=0

        for j in range(cols):
            if col1[j]:
                for row in range(rows):
                    matrix[row][j]=0
        
        return
                
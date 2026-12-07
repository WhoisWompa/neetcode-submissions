class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows,cols = len(matrix),len(matrix[0])
        mark = [[matrix[r][c] for c in range(cols)] for r in range(rows)]

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j]==0:
                    for row in range(rows):
                        mark[row][j] = 0
                    for col in range(cols):
                        mark[i][col] = 0
        
        for i in range(rows):
            for j in range(cols):
                matrix[i][j]=mark[i][j]

        return
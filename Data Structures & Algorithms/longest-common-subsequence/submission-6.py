class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        rows = len(text2)+1
        cols = len(text1)+1
        Table = [[0 for i in range(cols)] for j in range(rows)]
        for row in range(1,rows):
            for col in range(1,cols):
                if text2[row-1]==text1[col-1]:
                    Table[row][col] = 1 + Table[row-1][col-1]
                else:
                    Table[row][col] = max(Table[row-1][col],Table[row][col-1])
        
        return Table[rows-1][cols-1]
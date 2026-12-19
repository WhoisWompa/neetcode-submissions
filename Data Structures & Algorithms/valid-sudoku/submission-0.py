class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row,col = len(board), len(board[0])
        row_count = defaultdict(set)
        col_count = defaultdict(set)
        square_count = defaultdict(set)

        for i in range(row):
            for j in range(col):
                num = board[j][i]
                if num==".":
                    continue
                if num in row_count[i] or num in col_count[j] or num in square_count[tuple([j//3,i//3])]:
                    return False
                row_count[i].add(num)
                col_count[j].add(num)
                square_count[tuple([j//3,i//3])].add(num)
                
        return True
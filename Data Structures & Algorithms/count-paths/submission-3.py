class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m==1 and n==1:
            return 1

        res = 0
        stack = [(0,0)]
        end = (m-1,n-1)
        while stack:
            row_cur,col_cur = stack.pop()
            if row_cur+1<m:
                down_neighbour = (row_cur+1,col_cur)
                if down_neighbour!=end:
                    stack.append(down_neighbour)
                else:
                    res+=1
            if col_cur+1<n:
                right_neighbour = (row_cur,col_cur+1)
                if right_neighbour!=end:
                    stack.append(right_neighbour)
                else:
                    res+=1
        return res
            
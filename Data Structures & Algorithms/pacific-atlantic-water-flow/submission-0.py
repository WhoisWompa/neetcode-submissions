class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows,cols = len(heights),len(heights[0])
        visited_atlantic = [[False for i in range(cols)] for k in range(rows)]
        visited_pacific = [[False for i in range(cols)] for k in range(rows)]
        ud = [1,-1,0,0]
        lr = [0,0,1,-1]
        def dfs(start,visited):
            while start:
                pos = start.pop()
                r,c = pos[0],pos[1]
                for i in range(4):
                    rn,cn = r+ud[i],c+lr[i]
                    if 0<=rn<rows and 0<=cn<cols:
                        if heights[r][c]<=heights[rn][cn] and not visited[rn][cn]:
                            visited[rn][cn] = True
                            start.append([rn,cn])
            return visited

        pacific_stack = []
        for c in range(cols):
            visited_pacific[0][c] = True
            pacific_stack.append((0, c))
        for r in range(rows):
            visited_pacific[r][0] = True
            pacific_stack.append((r, 0))

        atlantic_stack = []
        for c in range(cols):
            visited_atlantic[rows-1][c] = True
            atlantic_stack.append((rows-1, c))
        for r in range(rows):
            visited_atlantic[r][cols-1] = True
            atlantic_stack.append((r, cols-1))
        visited_pacific = dfs(pacific_stack,visited_pacific)
        visited_atlantic = dfs(atlantic_stack,visited_atlantic)
        result = []
        for j in range(rows):
            for k in range(cols):
                if visited_atlantic[j][k] and visited_pacific[j][k]:
                    result.append([j,k])
        return result
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        from collections import deque
        island = 0
        row = len(grid)
        col = len(grid[0])
        coordinates = {}
        horizontal = [1,-1,0,0]
        vertical = [0,0,1,-1]
        for r in range(row):
            for c in range(col):
                coordinates[(r,c)] = False
        queue = deque()
        for coordinate,visited in coordinates.items():
            if visited:
                continue
            visited = True
            r = coordinate[0]
            c = coordinate[1]
            main = grid[r][c]
            if main =="1":
                queue.append((r,c))
                while queue:
                    r,c = queue.popleft()
                    for i in range(4):
                        n_row = r+vertical[i]
                        n_col = c+horizontal[i]
                        if (n_row,n_col) in coordinates and coordinates[(n_row,n_col)]==True:
                            continue
                        elif (n_row,n_col) in coordinates and coordinates[(n_row,n_col)]==False:
                            coordinates[(n_row,n_col)] = True
                            neighbour = grid[n_row][n_col]
                            if neighbour == "1":
                                queue.append((n_row,n_col))
                    if len(queue)==0:
                        island+=1
        return island
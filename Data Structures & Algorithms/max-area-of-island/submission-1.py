class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        from collections import deque
        row = len(grid)
        col = len(grid[0])
        coordinates = {}
        horizontal = [1,-1,0,0]
        vertical = [0,0,1,-1]
        max_area = 0
        for r in range(row):
            for c in range(col):
                coordinates[(r,c)] = False
        queue = deque()
        for coordinate,visited in coordinates.items():
            if visited:
                continue
            coordinates[coordinate] = True
            r = coordinate[0]
            c = coordinate[1]
            main = grid[r][c]
            if main ==1:
                area = 0
                queue.append((r,c))
                while queue:
                    area+=1
                    r,c = queue.popleft()
                    for i in range(4):
                        n_row = r+vertical[i]
                        n_col = c+horizontal[i]
                        if (n_row,n_col) in coordinates and coordinates[(n_row,n_col)]==True:
                            continue
                        elif (n_row,n_col) in coordinates and coordinates[(n_row,n_col)]==False:
                            coordinates[(n_row,n_col)] = True
                            neighbour = grid[n_row][n_col]
                            if neighbour == 1:
                                queue.append((n_row,n_col))
                max_area = max(max_area,area)
        return max_area
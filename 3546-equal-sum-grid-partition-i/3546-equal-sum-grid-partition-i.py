class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        m,n = len(grid), len(grid[0])
        total = sum(sum(row) for row in grid)
        if total %2 != 0: return False
        target = total //2

        running = 0
        for i in range(m-1):
            running += sum(grid[i])
            if running == target: return True

        running = 0
        for j in range(n-1):
            for i in range(m):
                running += grid[i][j]
            if running  == target: return True

        return False

# === City Grid Path Optimization ===
def empty(m, n):
    """
    Takes in two integers m and n and returns an empty m x n grid.
    """
    if m == 0:
        return []
    else:
        return [[0]*n] + empty(m-1, n)

def copy(grid):
    """
    Returns a deep copy of the grid.
    """
    if grid == []:
        return []
    else:
        return [grid[0][:]] + copy(grid[1:])

def increase_row(grid, y, cost):
    """
    Takes in a grid, a y-coordinate, and a cost.
    Returns all blocks in row y increased by cost.
    """
    def helper(row, x):
        """
        Increases every element in row by cost.
        Stops once x reaches the length of row.
        """
        if x == len(row):
            return
        row[x] += cost
        helper(row, x+1)
    helper(grid[y], 0)

def increase_col(grid, x, cost):
    """
    Returns all cells in column x increased by cost.
    """
    def helper(i):
        """
        Increases the value in column x for each row.
        Stops once m reaches the number of rows in grid. 
        """ 
        if i == len(grid):
            return
        grid[i][x] += cost
        helper(i+1)
    helper(0)

def distance_from(grid, x, y, memo=None):
    """
    Returns the shortest path from (y, x) to (0, 0).
    """
    if memo is None:
        memo = {}
    if (y, x) in memo:
        return memo[(y, x)]
    if y == 0 and x == 0:
        return grid[0][0]
    
    total = grid[y][x]
    if y == 0:
        total += distance_from(grid, x-1, y, memo)
    elif x == 0:
        total += distance_from(grid, x, y-1, memo)
    else:
        total += min(distance_from(grid, x-1, y, memo), distance_from(grid, x, y-1, memo))
    
    memo[(y, x)] = total
    return total

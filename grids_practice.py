from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        count = 0

        print("--- Starting Island Search ---")
        for r in range(rows):
            for c in range(cols):
                # The main loop scans for the start of a new, unvisited island.
                if grid[r][c] == '1':
                    count += 1
                    print(f"\nFound the start of a new island at ({r}, {c}). Island count is now {count}.")
                    print("---------------------------------------------")
                    # Call DFS to explore and "sink" this entire island.
                    self.dfs(grid, r, c, indent="  ")

        print("\n--- Search Complete ---")
        return count

    def dfs(self, grid: List[List[str]], r: int, c: int, indent: str):
        rows, cols = len(grid), len(grid[0])

        print(f"{indent}DFS scout is visiting ({r}, {c})...")
        
        # Base Case: Stop if out of bounds or on water.
        if not (0 <= r < rows and 0 <= c < cols):
            print(f"{indent}--> Path is out of bounds. Turning back.")
            return
        if grid[r][c] != '1':
            print(f"{indent}--> Path is water or already visited ('{grid[r][c]}'). Turning back.")
            return

        # Mark the current cell as visited by "sinking" it.
        print(f"{indent}--> It's land! Sinking cell ({r}, {c}).")
        grid[r][c] = '0'

        # Recurse on all four neighbors.
        print(f"{indent}   Exploring DOWN...")
        self.dfs(grid, r + 1, c, indent + "  ")
        
        print(f"{indent}   Exploring UP...")
        self.dfs(grid, r - 1, c, indent + "  ")

        print(f"{indent}   Exploring RIGHT...")
        self.dfs(grid, r, c + 1, indent + "  ")
        
        print(f"{indent}   Exploring LEFT...")
        self.dfs(grid, r, c - 1, indent + "  ")

        print(f"{indent}Finished exploring from ({r}, {c}). Backtracking.")

# --- Example Usage ---
island_map = [
  ["1", "1", "0", "0", "0"],
  ["1", "1", "0", "0", "0"],
  ["0", "0", "1", "0", "0"],
  ["0", "0", "0", "1", "1"]
]

solver = Solution()
number_of_islands = solver.numIslands(island_map)
print(f"\nFinal Answer: {number_of_islands}")
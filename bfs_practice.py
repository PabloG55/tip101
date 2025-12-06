import collections

def bfs_shortest_path(grid):
    rows, cols = len(grid), len(grid[0])
    queue = collections.deque()
    visited = set()

    # 1. Find the starting 'S'
    start_found = False
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'S':
                print(f"Found start at ({r}, {c}). Initializing queue.")
                queue.append((r, c, 0))
                visited.add((r, c))
                start_found = True
                break
        if start_found:
            break
    
    directions = [(0, 1, "Right"), (0, -1, "Left"), (1, 0, "Down"), (-1, 0, "Up")]

    # 2. Start the main BFS loop
    while queue:
        r, c, distance = queue.popleft()
        print(f"\n--- Dequeueing ({r}, {c}) at distance {distance} ---")
        print(f"Current Queue: {list(queue)}")

        # 3. Check if we've reached the end
        if grid[r][c] == 'E':
            print(f"SUCCESS: Found the end at ({r}, {c})!")
            return distance

        # 4. Explore neighbors
        print(f"Exploring neighbors of ({r}, {c}):")
        for dr, dc, direction_name in directions:
            new_r, new_c = r + dr, c + dc
            
            print(f"-> Checking {direction_name} neighbor at ({new_r}, {new_c})...")

            # 5. Check if the neighbor is valid
            if not (0 <= new_r < rows and 0 <= new_c < cols):
                print("   INVALID: Out of bounds.")
            elif grid[new_r][new_c] == 'X':
                print("   INVALID: It's a wall.")
            elif (new_r, new_c) in visited:
                print("   INVALID: Already visited.")
            else:
                # 6. Add valid neighbors to the queue and visited set
                print(f"   VALID. Adding ({new_r}, {new_c}) to queue with distance {distance + 1}.")
                visited.add((new_r, new_c))
                queue.append((new_r, new_c, distance + 1))

    # 7. If the queue becomes empty, no path was found
    return -1

# --- Example Usage ---

# CORRECTED MAZE with a valid path
maze = [
    ['S', 'O', 'O', 'X'],
    ['O', 'X', 'O', 'O'],
    ['O', 'O', 'O', 'O'],
    ['X', 'O', 'X', 'E']
]

path_length = bfs_shortest_path(maze)

print("\n--- Search Complete ---")
if path_length != -1:
    print(f"The shortest path is {path_length} steps long.")
else:
    print("No path was found from 'S' to 'E'.")
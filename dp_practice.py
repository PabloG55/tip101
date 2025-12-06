matrix = [
    ["1", "0", "1", "0", "0"],
    ["1", "0", "1", "1", "1"],
    ["1", "1", "1", "1", "1"],
    ["1", "0", "0", "1", "0"]
]

max_side_length = 0
rows, cols = len(matrix), len(matrix[0])

# DP table with padding
dp = [[0] * (cols + 1) for _ in range(rows + 1)]

print("--- Starting DP Table Calculation ---")
# Iterate through the matrix to fill the DP table
for r in range(1, rows + 1):
    for c in range(1, cols + 1):
        print(f"\nCalculating for dp[{r}][{c}] (corresponds to matrix[{r-1}][{c-1}])...")
        
        # Check the value in the original matrix
        if matrix[r - 1][c - 1] == '1':
            print(f"  -> Original matrix cell is '1'.")
            
            # Get the values of the three neighbors from the DP table
            top = dp[r - 1][c]
            left = dp[r][c - 1]
            diag = dp[r - 1][c - 1]
            print(f"  -> Neighbor values in DP table: Top={top}, Left={left}, Diagonal={diag}")
            
            # Find the minimum of the three neighbors
            min_neighbor = min(top, left, diag)
            print(f"  -> Minimum of neighbors is: {min_neighbor}")
            
            # Apply the DP relation
            dp[r][c] = 1 + min_neighbor
            print(f"  => Assigning dp[{r}][{c}] = 1 + {min_neighbor} = {dp[r][c]}")
            
            # Update the max side length
            if dp[r][c] > max_side_length:
                print(f"  *** New max side length found: {dp[r][c]} ***")
                max_side_length = max(max_side_length, dp[r][c])
        else:
            print(f"  -> Original matrix cell is '0'. Assigning dp[{r}][{c}] = 0.")

# Print the final DP table
print("\n--- Final DP Table ---")
for row_data in dp:
    print(row_data)

# The final answer is the area of the largest square
print("\n--- Final Result ---")
print(f"Max side length found: {max_side_length}")
print(f"Area of the maximal square is: {max_side_length * max_side_length}")
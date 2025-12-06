from typing import List


def two_sum(nums: list[int], target: int) -> list[int]:
    res = {}
    for i, num in enumerate(nums):
        needed = target - num
        if needed in res:
            return [res.get(needed, 0), i]
        res[num] = i
    
#print(two_sum([3, 3], 6))


""" 
Find two indices of numbers in the list that add up to the target.

Example:
nums = [2, 7, 11, 15], target = 9 -> [0, 1]
nums = [3, 2, 4], target = 6 -> [1, 2]
nums = [3, 3], target = 6 -> [0, 1]

Constraints:
- 2 <= len(nums) <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
"""

# Input: s = "  the sky is  blue  "
# Output: "blue is sky the"
s = "  the sky is  blue  "

def reverse_words(s):
    converted = s.strip().split()
    res = []

    for i in range(len(converted) - 1, -1, -1):
        res.append(converted[i])

    return " ".join(res)

print(reverse_words(s))



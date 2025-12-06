"""
Write a function sort_list_by_parity() that takes in an integer list nums as a parameter and moves all the even integers at the beginning of the list followed by all the odd integers. The function returns any list that satisfies this condition.
"""


def sort_array_by_parity(nums):
    l = 0
    r = len(nums) - 1

    while l < r:
        if nums[l] % 2 != 0 and nums[r] % 2 == 0:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
        else:
            r += 1

    

    return nums



nums = [3,1,2,4]
nums2 = [0, 1, 2]
print(sort_array_by_parity(nums))
print(sort_array_by_parity(nums2))
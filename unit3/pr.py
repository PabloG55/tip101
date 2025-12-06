
def moveZeros(nums: list[int]) -> list[int]:
    count = 0
    res = []

    for num in nums:
        if num == 0:
            count += 1
        else:
            res.append(num)

    for i in range(count):
        res.append(0)

    return res

# Input: nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]

print(moveZeros([]))

def intersect(nums1: list[int], nums2: list[int]) -> list[int]:
    d = {}
    res = []

    for num in nums1:
        d[num] = d.get(num, 0) + 1

    for num in nums2:
        if num in d and d[num] >= 1:
            res.append(num)
            d[num] -= 1
    
    return res 

print(intersect([1,2,2,1], [2,2]))

def solution(h, n):
    i = 0

    if len(h) < len(n):
        return -1
    
    while i < len(h):
        slice = h[i:len(n)]
        if slice == n:
            return i
        i += len(n) - 1

    
    return -1

print(solution("leetcode", "leeto"))


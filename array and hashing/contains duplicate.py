
# Approach: Use a Hash Set (seen) to track visited numbers. 
# If the current number is already in seen, return True immediately.

def contain_duplicate(arr):
    seen = set()
    for i in arr:
        if i in seen:
            return True
        else: 
            seen.add(i)
    return False

arr = [4,1,4,3,2,5,2,3,2,3,1]
print(contain_duplicate(arr))

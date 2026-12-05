def majorityElement(arr):
    count = 0
    candidate = None
    for person in arr:
        if count == 0:
            candidate = person
        if person == candidate:
            count += 1
        else:
            count -= 1
            
    # Verify candidate actually appears > n/2 times
    if arr.count(candidate) > len(arr) // 2:
        return candidate
    return None

arr = [4,1,4,3,2,5,2,3,2,3,1]
print(majorityElement(arr))

def frequency (arr):
    freq_count = {}
    for i in range (len(arr)):
        if arr[i] not in freq_count:
            freq_count[arr[i]] = 1
        else:
            freq_count[arr[i]] += 1
    return freq_count

arr = [4,1,4,3,2,5,2,3,2,3,1]
print(frequency(arr))
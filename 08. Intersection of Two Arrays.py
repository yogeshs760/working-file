def intersection(nums1, nums2):
    set1 = set(nums1)
    result = []

    for num in nums2:
        if num in set1:
            result.append(num)
            set1.remove(num)

    return result

# Example
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
print(intersection(nums1, nums2))  # Output: [9, 4]
def missingNumber(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)

# Example
nums = [3, 0, 1]
print(missingNumber(nums))  # Output: 2
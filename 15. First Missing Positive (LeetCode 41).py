def firstMissingPositive(nums):
    n = len(nums)

    for i in range(n):
        # Swap nums[i] to its correct position (nums[i] - 1) while valid
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            correct_idx = nums[i] - 1
            nums[i], nums[correct_idx] = nums[correct_idx], nums[i]

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    return n + 1

# Example
nums = [3, 4, -1, 1]
print(firstMissingPositive(nums))  # Output: 2
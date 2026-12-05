def rotate(nums, k):
    n = len(nums)
    k %= n

    def reverse(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    reverse(0, n - 1)      # Step 1: Reverse whole array
    reverse(0, k - 1)      # Step 2: Reverse first k elements
    reverse(k, n - 1)      # Step 3: Reverse remaining elements

# Example
nums = [1, 2, 3, 4, 5, 6, 7]
rotate(nums, 3)
print(nums)  # Output: [5, 6, 7, 1, 2, 3, 4]
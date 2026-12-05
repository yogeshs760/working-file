def subarraySum(nums, k):
    count = 0
    curr_sum = 0
    prefix_counts = {0: 1}  # Base case: a prefix sum of 0 occurs once

    for num in nums:
        curr_sum += num
        if (curr_sum - k) in prefix_counts:
            count += prefix_counts[curr_sum - k]
        prefix_counts[curr_sum] = prefix_counts.get(curr_sum, 0) + 1

    return count

# Example
nums = [1, 2, 3]
k = 3
print(subarraySum(nums, k))  # Output: 2
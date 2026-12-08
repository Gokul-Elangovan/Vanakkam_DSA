# Same kind of problem 

# Maximum Sum of a Subarray of Size K

def max_sum_subarray(nums,k):

    window_size=sum(nums[:k])
    max_value=window_size

    for right in range(k,len(nums)-1):
        window_size+=nums[right]
        window_size-=nums[right-k]
        print(right,k)
        max_value=max(max_value,window_size)
    return max_value

nums = [4, 2, 10, 3, 8, 1, 5]
k = 3
result=max_sum_subarray(nums,k)
print(result)

# === Revision Notes ===
# Pattern: Fixed-Size Sliding Window
#
# Method:
#   - Calculate the initial sum of the first k elements.
#   - Add the next element entering the window.
#   - Remove the element leaving the window.
#   - Track the maximum window sum after each update.
#
# Time Complexity: O(N) — linear traversal.
# Space Complexity: O(1) — constant extra variables.
#
# Important Correction:
#   - Current loop uses range(k, len(nums)-1).
#   - This skips the final possible window.
#   - Use range(k, len(nums)) to process every window.
# ======================

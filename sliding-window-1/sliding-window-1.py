def max_sum(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for right in range(k, len(nums)):
        # print(max_sum)
        window_sum += nums[right]
        window_sum -= nums[right - k]

        max_sum = max(max_sum, window_sum)
        
    return max_sum


print(max_sum([2, 1, 5, 1, 3, 2], 3))
# 70

# === Revision Notes ===
# Pattern: Fixed-Size Sliding Window
#
# Method:
#   - Calculate the sum of the first k elements.
#   - Store the initial sum as max_sum.
#   - Slide the window one position at a time.
#   - Add the incoming element nums[right].
#   - Subtract the outgoing element nums[right-k].
#   - Update max_sum after every slide.
#
# Time Complexity: O(N) — O(k) initialization + O(N-k) window updates.
# Space Complexity: O(1) — constant extra variables.
# Assumption: 1 <= k <= len(nums).
# ======================

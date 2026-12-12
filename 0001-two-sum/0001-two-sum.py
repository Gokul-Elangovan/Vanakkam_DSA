class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        arr = sorted((num, i) for i, num in enumerate(nums))

        left = 0
        right = len(arr) - 1

        while left < right:
            current_sum = arr[left][0] + arr[right][0]

            if current_sum == target:
                return [arr[left][1], arr[right][1]]

            elif current_sum > target:
                right -= 1

            else:
                left += 1

        return []

# === Revision Notes ===
# Pattern: Sorting + Two Pointers
#
# Method:
#   - Store (number, original_index) pairs.
#   - Sort pairs based on number.
#   - Initialize left and right pointers.
#   - If sum == target, return original indices.
#   - If sum > target, decrement right.
#   - If sum < target, increment left.
#
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# ======================
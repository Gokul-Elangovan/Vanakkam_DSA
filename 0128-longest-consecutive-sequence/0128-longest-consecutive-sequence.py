class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        seen = set(nums)
        longest = 0

        for num in seen:

            if num - 1 not in seen:

                count = 1
                current = num

                while current + 1 in seen:
                    current += 1
                    count += 1

                longest = max(longest, count)

        return longest


# === Revision Notes ===
# Pattern: Hash Set + Sequence Start Detection + Sequence Expansion
#
# Method:
#   - Convert the input array into a hash set to remove duplicates
#     and enable O(1) average membership lookup.
#   - Iterate through each distinct element in the hash set.
#   - Check whether the predecessor (num - 1) exists.
#   - If the predecessor is absent, identify it as a sequence start.
#   - Expand the sequence by checking consecutive successor values.
#   - Increment the count for every consecutive element found.
#   - Update the maximum sequence length and return it.
#
# Key Learning:
#   - Sorting is unnecessary when only element existence matters.
#   - Identifying sequence starts prevents repeated computations.
#   - Nested loops do not always result in O(N^2) complexity.
#   - Aggregate analysis measures the combined work across iterations.
#   - Iterate over the set instead of the original list to avoid
#     repeated sequence expansion caused by duplicate elements.
#
# Time Complexity: O(N) average — set creation, outer traversal
#                  and combined inner loop operations.
# Space Complexity: O(N) — hash set storing distinct elements.
# Previous Time Complexity: O(N log N) — sorting-based approach.
# ======================

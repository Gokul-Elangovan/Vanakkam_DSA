class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=set()
        seen=set(nums2)
        for val in nums1:
            if val in seen:
                res.add(val)
            
        return list(res)


# === Revision Notes ===
# Pattern: Hashing + Set Membership Lookup
#
# Method:
#   - Convert nums2 into a hash set for efficient membership lookup.
#   - Initialize an empty result set to store unique common elements.
#   - Iterate through each element in nums1.
#   - Check whether the current element exists in the hash set.
#   - If found, add it to the result set to avoid duplicates.
#   - Convert the result set into a list and return it.
#
# Key Learning:
#   - Previously, I used a list for membership lookup, which
#     performs a sequential search in O(m) time.
#   - Converting the list into a hash set reduces the average
#     lookup complexity from O(m) to O(1).
#   - This drastically reduces the number of search operations
#     by using additional memory (time-space trade-off).
#
# Time Complexity: O(N + M) average — set creation and traversal.
# Space Complexity: O(M) — hash set and result set.
# Previous Time Complexity: O(N * M) — repeated linear searches.
# ======================

class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        arr=s
        left=0
        right=len(arr)-1
        while left < right:
            # temp=arr[left]
            # arr[left]=arr[right]
            # arr[right]=temp
            arr[left],arr[right]=arr[right],arr[left]
            left+=1
            right-=1

            
        print(arr)


# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (In-Place Swap)
#
# Method:
#   - Assign arr = s (references the same list in memory).
#   - Initialize left = 0 and right = len(arr) - 1.
#   - While left < right:
#       - Swap arr[left] and arr[right] using tuple unpacking.
#       - Increment left and decrement right.
#   - Print the reversed list arr.
#
# Key Observations:
#   - arr = s creates an alias rather than a copy, so mutations modify
#     s in-place.
#   - Python tuple unpacking swaps values without a temporary variable.
#   - Note: print(arr) is extra debug output left at the end (adds I/O
#     overhead but does not affect the in-place result).
#
# Time Complexity: O(N) — performs N // 2 swaps.
# Space Complexity: O(1) — modifies s in-place with constant pointers.
# ======================

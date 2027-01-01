class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        slow=0
        for fast in range(len(nums)):
            if nums[fast]!=val:
                nums[slow]=nums[fast]
                slow+=1
        return slow


# === Revision Notes ===
# Pattern: Two Pointers — Same Direction / In-Place Filtering
#
# Method:
#   - Initialize write pointer slow = 0.
#   - Traverse the array with read pointer fast from 0 to len(nums) - 1.
#   - Whenever nums[fast] != val:
#       - Copy nums[fast] to nums[slow].
#       - Increment slow by 1.
#   - Return slow as the count of kept elements.
#
# Key Observations:
#   - slow always marks the next position for a valid (non-val) element.
#   - All elements in nums[0 : slow] are guaranteed not equal to val.
#   - Works in-place without allocating a separate result array.
#
# Time Complexity: O(N) — single pass over nums.
# Space Complexity: O(1) — only constant pointer variables used.
# ======================

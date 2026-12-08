"""
Leetcode 283 - Move Zeroes

Pattern : Two Pointers : Same Direction
"""

nums = [0,1,2,0,0,0,3,4,5,0]
print(nums)
def move_zeros(nums):
    slow=0
    for fast in range(0,len(nums)):
        if nums[fast]!=0:
            nums[slow]=nums[fast]
            slow+=1
    nums[slow:]=[0] * (len(nums)-slow)
    print(nums)
    return nums[:slow]

print(move_zeros(nums))

# === Revision Notes ===
# Pattern: Two Pointers — Same Direction
#
# Method:
#   - Use one pointer to scan the array.
#   - Use another pointer to track the position where the next non-zero
#     element should be placed.
#   - Move non-zero elements forward.
#   - Fill the remaining positions with zeros or swap zeros with
#     non-zero values, depending on the implementation.
#   - Preserve the relative order of non-zero elements.
#
# Time Complexity: O(N) — single traversal or two linear passes.
# Space Complexity: O(1) — in-place modification.
# ======================

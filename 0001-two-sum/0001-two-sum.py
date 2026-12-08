# Two Sum  = > finding the the sum of two nums is equal to target sum
# Example : [2, 7, 11, 15], target = 9 => [0, 1]


print("Two Sum Problem")

nums=[2, 7, 11, 15]


# print(left,right)

def TwoSum(nums):
    left=0
    right=len(nums)-1
    target=21
    while left < right :
        sum=nums[left]+nums[right]
        if sum==target:
            return left,right
        elif sum>target:
            right-=1
        elif sum<target:
            left+=1
    return "No Found"
print(TwoSum(nums))

# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (Sorted Array)
#
# Method:
#   - Initialize left at the beginning and right at the end.
#   - Calculate nums[left] + nums[right].
#   - If the sum equals target, return the required indices.
#   - If the sum is smaller, move left forward.
#   - If the sum is larger, move right backward.
#
# Time Complexity: O(N) — one traversal using two pointers.
# Space Complexity: O(1) — constant extra variables.
#
# Assumption:
#   - This approach requires a sorted array.
#   - If the original problem requires original indices from an unsorted
#     array, use a hash map or preserve the original indices while sorting.
# ======================

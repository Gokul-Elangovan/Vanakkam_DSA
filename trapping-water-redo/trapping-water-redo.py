# redo traping water problem 

# Input: height = [4,2,0,3,2,5]
# Output: 9

def trapping_rain_water(heights):
    left_max=0
    right_max=0
    left=0
    right=len(heights)-1
    water=0

    while left<right:
        if heights[left]<=heights[right]:
            if heights[left]>=left_max:
                left_max=heights[left]
            else:
                water+=(left_max-heights[left])
            left+=1
        else:
            if heights[right]>=right_max:
                right_max=heights[right]
            else:
                water+=(right_max-heights[right])
            right-=1
        
    return water

res=trapping_rain_water(heights = [4,2,0,3,2,5])

print(res)

# === Revision Notes ===
# Pattern: Two Pointers — Trapping Rain Water
#
# Core Idea:
#   Water trapped at an index depends on the minimum of the maximum
#   heights on its left and right, minus its current height.
#
# Two-Pointer Method:
#   - Start with left and right pointers at both ends.
#   - Maintain left_max and right_max.
#   - Process the side with the smaller current boundary.
#   - Update its maximum height or calculate trapped water.
#   - Move the corresponding pointer inward.
#
# Time Complexity: O(N) — each position is processed once.
# Space Complexity: O(1) — constant extra variables.
# ======================

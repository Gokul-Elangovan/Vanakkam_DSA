"""
42. Trapping Rain Water (Two Pointers)
Time Complexity: O(N) — every element is processed once.
Space Complexity: O(1) — constant extra variables.
"""


def trapping_rain_water(heights: list[int]) -> int:
    left = 0
    right = len(heights) - 1
    left_max = 0
    right_max = 0
    water = 0

    while left < right:
        if heights[left] <= heights[right]:
            if heights[left] >= left_max:
                left_max = heights[left]
            else:
                water += left_max - heights[left]
            left += 1
        else:
            if heights[right] >= right_max:
                right_max = heights[right]
            else:
                water += right_max - heights[right]
            right -= 1

    return water


if __name__ == "__main__":
    assert trapping_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trapping_rain_water([4, 2, 0, 3, 2, 5]) == 9
    print("All assertions passed.")

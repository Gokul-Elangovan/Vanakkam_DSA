class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # nums = [5,7,7,8,8,10]
        def search(search):
            left=0
            right=len(nums)
            result=-1
            while left<right:
                mid=(left+right)//2

                if nums[mid]<target:
                    left=mid+1
                elif nums[mid]==target:
                    result=mid
                    if search:
                        right=mid
                    else:
                        left=mid+1
                elif nums[mid]>target:
                    right=mid
            return result

        
        return search(True),search(False)

"""
Approach: Two Binary Searches

Goal:
Find the first and last occurrence of the target in a sorted array.
If the target is not present, return [-1, -1].

Logic:

1. Perform the first binary search to find the first occurrence:
   - If nums[mid] < target:
         Move left = mid + 1 because the target can only be on the right.
   - If nums[mid] == target:
         Store mid as a potential first occurrence.
         Move right = mid to search for an earlier occurrence.
   - If nums[mid] > target:
         Move right = mid because the target can only be on the left.

2. Perform the second binary search to find the last occurrence:
   - If nums[mid] < target:
         Move left = mid + 1 because the target can only be on the right.
   - If nums[mid] == target:
         Store mid as a potential last occurrence.
         Move left = mid + 1 to search for a later occurrence.
   - If nums[mid] > target:
         Move right = mid because the target can only be on the left.

3. Return the first and last positions.
   If the target does not exist, the corresponding position remains -1.

Why use two binary searches?
The first search keeps looking for an earlier occurrence.
The second search keeps looking for a later occurrence.

Time Complexity: O(log N)
Space Complexity: O(1)
"""
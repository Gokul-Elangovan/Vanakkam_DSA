class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        left=0
        m=len(matrix)
        n=len(matrix[0])
        right=(m*n)-1

        while left<=right:
            mid=(left+right)//2
            mid_value=matrix[int(mid/n)][mid%n]

            if mid_value==target:
                return True
            elif mid_value>=target:
                right=mid-1
            else:
                left=mid+1
        return False

# === Revision Notes ===
# Pattern: Binary Search on a Virtual 1D Matrix
#
# Method:
#   - Treat the m x n matrix as a sorted array of m*n elements.
#   - The virtual search range is from 0 to (m*n)-1.
#   - Convert mid into matrix coordinates:
#       row = mid // n
#       column = mid % n
#   - Compare matrix[row][column] with target.
#   - If the value is smaller, move left forward.
#   - If the value is greater, move right backward.
#
# Time Complexity: O(log(M*N)) — binary search over all virtual positions.
# Space Complexity: O(1) — no flattened matrix is created.
# Assumption: Matrix is non-empty and globally sorted across rows.
# ======================

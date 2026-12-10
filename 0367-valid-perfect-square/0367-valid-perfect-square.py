class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        
        left=0
        right=num
        
        while left<=right:
            mid=(left+right)//2
            ans=mid*mid
            # return mid
            if ans == num:
                return True
            elif ans>num:
                right=mid-1
            elif ans<num:
                left=mid+1
        
        return False
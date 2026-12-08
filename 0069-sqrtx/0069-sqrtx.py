class Solution:
    def mySqrt(self, x: int) -> int: 
        left=0
        right=x   
        sqrt=0
        while left<=right:
            mid = (left+right)//2

            s_value=mid*mid
            if s_value==x:
                return mid
            
            elif s_value<x:
                sqrt=mid
                left=mid+1
            elif s_value>x:
                right=mid-1
        return sqrt

        
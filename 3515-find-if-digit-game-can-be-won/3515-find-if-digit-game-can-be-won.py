class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:

        single_digit=0
        double_digit=0
        
        for i in range(0,len(nums)):
            if nums[i]<=9:
                single_digit+=nums[i]
                
            elif nums[i]>=10:
                double_digit+=nums[i]
                # return nums[i]
        # return single_digit,double_digit

        if single_digit>double_digit or single_digit<double_digit :
            return True
        return False

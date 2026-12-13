class Solution:
    def addDigits(self, num: int) -> int:
        
        
        while num>9:
            num=int(num/10) + (num%10)           
        return num
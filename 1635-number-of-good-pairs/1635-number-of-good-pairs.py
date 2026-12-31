class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        
        count=0
        freq={}
        # nums = [1, 2, 3, 1, 1, 3]
        for num in nums:
            
            if num in freq:
                count+=freq[num]
                freq[num]+=1
            else:
                freq[num]=1
        return count
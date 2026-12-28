class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
        freq={}

        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for id,val in freq.items():
            if val==1:
                return id
        return -1

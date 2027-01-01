class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewels_set=set(jewels)
        sum=0
        for stone in stones:
            if stone in jewels_set:
                sum+=1
        return sum
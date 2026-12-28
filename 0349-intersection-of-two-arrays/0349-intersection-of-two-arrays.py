class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res=set()
        seen=set(nums2)
        for val in nums1:
            if val in seen:
                res.add(val)
            
        return list(res)
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        """
        #set1={}
        # set2={}
        # for val1,val2 in zip(ransomNote,magazine):
        #     if val1 in set1:
        #         set1[val1]+=1
        #     else:
        #         set1[val1]=1
        #     if val2 in set2:
        #         set2[val2]+=1
        #     else:
        #         set2[val2]=1
        # return set1==set2 """


        # required={}
        available={}

        for val in magazine:
            if val in available:
                available[val]+=1
            else:
                available[val]=1
        # print(available)
        
        for val in ransomNote:
            if available.get(val,0)==0:
                return False
            elif available[val]>0:
                available[val]-=1
        return True


# === Revision Notes ===
# Pattern: Hashing + Frequency Counting + Frequency Decrement
#
# Method:
#   - Initialize a dictionary to store available character frequencies.
#   - Traverse the magazine and count each character's occurrences.
#   - Traverse each character in ransomNote.
#   - Check whether the character exists with a positive frequency.
#   - If unavailable, return False immediately.
#   - Otherwise, decrement its available frequency by one.
#   - Return True after successfully consuming all required characters.
#
# Key Learning:
#   - Frequency maps can track and consume available resources.
#   - zip() stops when the shortest iterable is exhausted.
#   - Dictionary equality requires exact key-value matches.
#   - Accessing a missing dictionary key raises a KeyError.
#   - Use dict.get(key, 0) to safely handle missing keys.
#
# Time Complexity: O(N + M) average — two sequential traversals.
# Space Complexity: O(1) — at most 26 lowercase character keys.
# ======================

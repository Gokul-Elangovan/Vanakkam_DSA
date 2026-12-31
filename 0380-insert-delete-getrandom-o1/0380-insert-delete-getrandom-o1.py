import random 

class RandomizedSet:

    def __init__(self):
        self.map={}
        self.array=[]


    def insert(self, val: int) -> bool:
        if val not in self.map:
            self.map[val]=len(self.array)
            self.array.append(val)
            
            return True
        return False
        # print(self.array)
        # pass

    def remove(self, val: int) -> bool:
        # [10, 20, 30, 40, 50]
        """
        Dict={
            10:0,
            20:1,
            30:2,
            40:3
        }

        array=[10, 20, 30, 40, 50]

        """
        if val not in self.map:
            return False

        idx=self.map[val]  # idx=1
        last_val=self.array[-1]  #last_val= 50

        self.array[idx]=last_val  #arr[1] = 50
        self.map[last_val] = idx
        self.array.pop()
        del self.map[val]
        return True

    def getRandom(self) -> int:
        
        return random.choice(self.array)
        # print(self.array)
        # pass


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(10)
# obj.insert(20)
# obj.insert(30)
# obj.insert(40)
# obj.insert(50)
# # param_2 = obj.remove(val)
# param_3 = obj.getRandom()
# print(param_3)\


# === Revision Notes ===
# Pattern: Hash Map + Dynamic Array + Swap and Pop
#
# Method:
#   - Initialize a dictionary and a list using __init__().
#   - The dictionary stores elements as keys and their indices as values.
#   - The list stores elements for direct index-based access.
#
#   - Insert:
#       - Check whether the element already exists in the dictionary.
#       - Store the element and its index in the dictionary.
#       - Append the element to the list.
#
#   - Remove:
#       - Check whether the element exists in the dictionary.
#       - Retrieve its index using the dictionary.
#       - Retrieve the last element of the list.
#       - Replace the element to be removed with the last element.
#       - Update the index of the moved element in the dictionary.
#       - Remove the last element using pop().
#       - Delete the removed element's entry from the dictionary.
#
#   - GetRandom:
#       - Use random.choice() to retrieve a uniformly random element
#         from the list in O(1) average time.
#
# Key Learning:
#   - A dictionary provides O(1) average membership and index lookup.
#   - A list provides O(1) direct index-based access.
#   - Removing an element from the middle of a list takes O(N)
#     because the remaining elements must shift.
#   - Swap and Pop avoids shifting when element order is unimportant.
#   - Combining data structures helps overcome their individual limitations.
#   - Always synchronize the dictionary and list after each modification.
#   - Use len(array) before appending or len(array) - 1 after
#     appending to avoid off-by-one indexing errors.
#   - Instance variables (self) maintain data across multiple method calls.
#
# Time Complexity:
#   - Insert: O(1) average/amortized.
#   - Remove: O(1) average/amortized.
#   - GetRandom: O(1) average.
#
# Space Complexity: O(N) â dictionary and list store N elements.
# ======================
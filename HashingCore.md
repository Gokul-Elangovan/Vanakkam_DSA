# **Hashing — Complete Interview Revision Notes**

## **1. Hashing Fundamentals**

- **Hashing:** A technique that converts a key into a hash value using a hash function to support efficient storage and retrieval.
- **Hash Function:** A function that maps a key to a hash value. The hash table uses this value to determine where to store or search for the entry.
- **Hash Table:** A data structure that stores entries using hashing, providing O(1) average insertion, deletion and lookup.
- **Hash Collision:** Occurs when two different keys produce the same hash value or map to the same table position.
- **Load Factor:** The ratio of the number of stored entries to the hash table's capacity.
- **Rehashing:** Rebuilding the hash table, typically when its capacity becomes insufficient, and redistributing existing entries.
- **Hashability:** An object is hashable if its hash value remains constant during its lifetime and objects that compare equal have equal hash values.
- **Amortized Complexity:** An occasional expensive operation, such as resizing, is distributed across multiple inexpensive operations.

## **2. Hash Set vs Hash Map**

| Feature                   | Hash Set (`set`)   | Hash Map (`dict`)              |
| ------------------------- | ------------------ | ------------------------------ |
| Stores                    | Unique elements    | Key-value pairs                |
| Duplicate keys            | Not allowed        | Not allowed                    |
| Duplicate values          | Not applicable     | Allowed                        |
| Membership lookup         | O(1) average       | O(1) average                   |
| Insertion                 | O(1) average       | O(1) average                   |
| Deletion                  | O(1) average       | O(1) average                   |
| Worst-case lookup         | O(n)               | O(n)                           |
| Primary purpose           | Existence checking | Finding associated information |
| Iteration order in Python | Not guaranteed     | Insertion order                |

**Key decision:** If you only need to know whether an element exists, use a set. If you need additional information about an element, such as its frequency, index or group, use a dictionary.

## **3. Collision Resolution Techniques**

Separate chaining

Multiple keys mapping to the same bucket are stored together.

Open addressing — Linear probing

When a position is occupied, search for another available position.

| Technique         | How it works                                                   |
| ----------------- | -------------------------------------------------------------- |
| Separate chaining | Store colliding entries in the same bucket using a collection. |
| Linear probing    | Check subsequent positions sequentially.                       |
| Quadratic probing | Check positions using quadratically increasing offsets.        |
| Double hashing    | Use a second hash function to determine the probing interval.  |

Python dictionaries and sets use open-addressing-based implementations in CPython.

# **4. Hashing Problem-Solving Patterns**

## **Pattern 1 — Membership Lookup**

- **Purpose:** Quickly determine whether an element exists in a collection.
- **Data Structure:** Hash set.
- **Approach:** Convert the reference collection into a set and check each element against it.
- **Key Insight:** Replace repeated linear searches with O(1) average membership checks.
- **Recognition Hint:** Exists, contains, common elements, valid elements, allowed characters.
- **Common Mistake:** Using a list for repeated membership checks, resulting in unnecessary nested-loop complexity.
- **Time Complexity:** O(n + m) for two collections, on average.
- **Space Complexity:** O(n) for the reference collection.

**Problems:**

- 771 — Jewels and Stones
- 349 — Intersection of Two Arrays
- 217 — Contains Duplicate
- 2215 — Find the Difference of Two Arrays

## **Pattern 2 — Frequency Counting**

- **Purpose:** Determine how many times each element occurs.
- **Data Structure:** Hash map, Counter or fixed-size frequency array.
- **Approach:** Store each element as a key and its occurrence count as the value.
- **Key Insight:** Frequency information helps identify duplicates, missing elements, unique elements and matching distributions.
- **Recognition Hint:** Occurrences, most frequent, least frequent, unique, duplicates, character counts.
- **Common Mistake:** Using a set when the number of occurrences matters.
- **Time Complexity:** O(n) average.
- **Space Complexity:** O(k), where k is the number of distinct elements.

**Problems:**

- 242 — Valid Anagram
- 383 — Ransom Note
- 136 — Single Number (XOR is more space-efficient)
- 387 — First Unique Character in a String
- 169 — Majority Element (Boyer–Moore is more space-efficient)

## **Pattern 3 — Complement Lookup**

- **Purpose:** Find two elements that satisfy a mathematical relationship.
- **Data Structure:** Hash map or hash set.
- **Approach:** Calculate the required complementary value for the current element and check whether it has already been encountered.
- **Key Insight:** Rather than searching for every possible pair, calculate exactly what value is needed.
- **Recognition Hint:** Pair sum, target sum, pair difference, matching values.
- **Common Mistake:** Inserting the current element before checking its complement and accidentally using the same element twice.
- **Time Complexity:** O(n) average.
- **Space Complexity:** O(n).

**Problems:**

- 1 — Two Sum
- 1679 — Max Number of K-Sum Pairs
- 532 — K-diff Pairs in an Array
- 454 — 4Sum II

## **Pattern 4 — Index Mapping**

- **Purpose:** Retrieve an element's position efficiently.
- **Data Structure:** Hash map with element as key and index as value.
- **Approach:** Store the required index for each encountered element.
- **Key Insight:** Storing positions avoids repeatedly searching the array.
- **Recognition Hint:** Return indices, distance between duplicates, previous occurrence, last seen position.
- **Common Mistake:** Overwriting an earlier index when the problem requires the first occurrence.
- **Time Complexity:** O(n) average for a single traversal.
- **Space Complexity:** O(n).

**Problems:**

- 1 — Two Sum
- 219 — Contains Duplicate II
- 2053 — Kth Distinct String in an Array

## **Pattern 5 — Grouping Using Hash Keys**

- **Purpose:** Group elements that share a common property.
- **Data Structure:** Hash map with a normalized signature as the key and a collection as the value.
- **Approach:** Create a common representation for equivalent elements and group them under the same key.
- **Key Insight:** Different inputs can belong to the same group when their normalized representation is identical.
- **Recognition Hint:** Group similar strings, equivalent objects, anagrams, matching patterns.
- **Common Mistake:** Using mutable lists as dictionary keys instead of hashable representations such as tuples.
- **Time Complexity:** Depends on signature generation. Group Anagrams using sorting takes O(n × k log k), where k is the maximum string length.
- **Space Complexity:** O(n × k) for storing groups and signatures.

**Problems:**

- 49 — Group Anagrams
- 249 — Group Shifted Strings
- 1002 — Find Common Characters (related frequency technique)

## **Pattern 6 — Bidirectional Character Mapping**

- **Purpose:** Verify whether two sequences follow the same one-to-one mapping.
- **Data Structure:** Two hash maps or a hash map and a set.
- **Approach:** Track mappings in both directions and reject inconsistent relationships.
- **Key Insight:** A valid one-to-one mapping requires forward and reverse uniqueness.
- **Recognition Hint:** Same pattern, character replacement, isomorphic strings.
- **Common Mistake:** Checking only the forward mapping and allowing multiple keys to map to the same value.
- **Time Complexity:** O(n) average.
- **Space Complexity:** O(k), where k is the number of distinct elements.

**Problems:**

- 205 — Isomorphic Strings
- 290 — Word Pattern
- 890 — Find and Replace Pattern

## **Pattern 7 — Consecutive Sequence Detection**

- **Purpose:** Find consecutive sequences without sorting.
- **Data Structure:** Hash set.
- **Approach:** Identify the beginning of a sequence by checking whether its predecessor is absent. Expand only from valid starting elements.
- **Key Insight:** Starting only from sequence boundaries avoids repeatedly traversing the same sequence.
- **Recognition Hint:** Longest consecutive sequence, missing predecessor, consecutive values in an unsorted array.
- **Common Mistake:** Expanding from every element, potentially resulting in O(n²) complexity.
- **Time Complexity:** O(n) average, with iteration over distinct elements.
- **Space Complexity:** O(n).

**Problems:**

\- 128 — Longest Consecutive Sequence

## **Pattern 8 — Prefix Sum + Hash Map**

- **Purpose:** Find or count contiguous subarrays satisfying a sum condition.
- **Data Structure:** Hash map storing prefix sum frequencies or indices.
- **Approach:** Maintain a cumulative sum and check whether the required earlier prefix sum exists.
- **Key Insight:** The sum between two positions equals the difference between their prefix sums.

\\[ P_j-P_i=k \\]

Therefore, the required previous prefix is:

\\[ P_i=P_j-k \\]

- **Recognition Hint:** Count subarrays with sum K, longest subarray with target sum, equal numbers of zeros and ones.
- **Common Mistakes:**
  - Forgetting to initialize the empty prefix sum.
  - Storing existence instead of frequency when counting subarrays.
  - Storing the latest index instead of the earliest index when finding the longest subarray.
- **Time Complexity:** O(n) average.
- **Space Complexity:** O(n).

**Problems:**

- 560 — Subarray Sum Equals K
- 525 — Contiguous Array
- 930 — Binary Subarrays With Sum
- 1248 — Count Number of Nice Subarrays

## **Pattern 9 — Modulo + Hashing**

- **Purpose:** Identify values or subarrays having compatible remainders.
- **Data Structure:** Hash map storing remainder frequencies or indices.
- **Key Insight:** When two prefix sums have the same remainder after division by K, their difference is divisible by K.

\\[ a\bmod k=b\bmod k \\]

\\[ (a-b)\bmod k=0 \\]

- **Recognition Hint:** Divisible by K, multiple of K, pairs divisible by a number.
- **Common Mistake:** Forgetting remainder zero, handling negative remainders incorrectly across languages, or ignoring minimum subarray length requirements.
- **Time Complexity:** O(n) average.
- **Space Complexity:** O(min(n, k)) for positive k when storing distinct remainders.

**Problems:**

- 974 — Subarray Sums Divisible by K
- 523 — Continuous Subarray Sum
- 1010 — Pairs of Songs With Total Durations Divisible by 60

## **Pattern 10 — Sliding Window + Hashing**

- **Purpose:** Find an optimal contiguous substring or subarray while maintaining frequency or uniqueness constraints.
- **Data Structure:** Hash set or frequency map.
- **Approach:** Expand the window, update hashing information and shrink the window whenever its constraint is violated.
- **Key Insight:** Maintain information about the current window instead of recalculating it after every movement.
- **Recognition Hint:** Longest substring, smallest window, at most K distinct elements, substring without duplicates.
- **Common Mistakes:**
  - Forgetting to update counts when shrinking.
  - Retaining keys whose frequency becomes zero when counting distinct elements.
  - Updating the result before the window becomes valid.
- **Time Complexity:** Typically O(n) average when each boundary advances at most n times.
- **Space Complexity:** O(k), where k is the maximum number of distinct elements tracked.

**Problems:**

- 3 — Longest Substring Without Repeating Characters
- 76 — Minimum Window Substring
- 438 — Find All Anagrams in a String
- 904 — Fruit Into Baskets
- 567 — Permutation in String

## **Pattern 11 — Frequency Map + Bucket Sort / Heap**

- **Purpose:** Retrieve the top K most frequent elements.
- **Data Structure:** Frequency map combined with buckets or a heap.
- **Approach:** Count frequencies first, then organize elements based on their frequencies.
- **Key Insight:** Hashing provides frequency information, while buckets or heaps provide frequency-based ordering.
- **Recognition Hint:** Top K frequent, highest frequency, frequency ranking.
- **Common Mistake:** Sorting every element when more efficient frequency-based approaches are available.
- **Time Complexity:** O(n) average using buckets, or O(n + u log K) using a size-K heap, where u is the number of unique elements.
- **Space Complexity:** Typically O(n) for buckets or O(u + K) for the heap approach.

**Problems:**

- 347 — Top K Frequent Elements
- 692 — Top K Frequent Words
- 451 — Sort Characters By Frequency

## **Pattern 12 — Hash Map + Array**

- **Purpose:** Combine efficient value lookup with direct indexed access.
- **Data Structure:** Hash map and dynamic array.
- **Approach:** Store elements in an array and their positions in a hash map. For deletion, swap the target with the final element and remove it.
- **Key Insight:** The hash map provides O(1) average lookup, and the array supports O(1) indexed access and efficient end removal.
- **Recognition Hint:** Constant-time insertion, deletion and random selection.
- **Common Mistake:** Forgetting to update the swapped element's index in the hash map.
- **Time Complexity:** O(1) average or amortized per operation.
- **Space Complexity:** O(n).

**Problems:**

- 380 — Insert Delete GetRandom O(1)
- 381 — Insert Delete GetRandom O(1) — Duplicates Allowed

## **Pattern 13 — Hash Map + Doubly Linked List**

- **Purpose:** Support fast lookup while maintaining an ordering of elements.
- **Data Structure:** Hash map and doubly linked list.
- **Approach:** Map keys directly to linked-list nodes. Update the list when elements are accessed, inserted or removed.
- **Key Insight:** Hashing provides fast node lookup, while the doubly linked list supports constant-time node removal and repositioning.
- **Recognition Hint:** Cache eviction, recently used elements, constant-time ordered updates.
- **Common Mistake:** Using an array to maintain recency, resulting in O(n) shifting.
- **Time Complexity:** O(1) average per cache operation.
- **Space Complexity:** O(capacity) for an LRU cache.

**Problems:**

- 146 — LRU Cache
- 460 — LFU Cache (requires additional frequency management)

## **Pattern 14 — Hash Map for Memoization**

- **Purpose:** Avoid recomputing previously solved subproblems.
- **Data Structure:** Hash map storing state and computed result.
- **Approach:** Check whether a result for the current state has already been calculated. If available, reuse it.
- **Key Insight:** Repeated recursive computation can be eliminated by caching results.
- **Recognition Hint:** Overlapping subproblems, recursive decisions, repeated states.
- **Common Mistake:** Creating an incomplete cache key that does not represent the entire state.
- **Complexity:** Depends on the number of unique states and work performed per state.

**Problems:**

- 70 — Climbing Stairs
- 198 — House Robber
- 139 — Word Break
- 322 — Coin Change

## **Pattern 15 — Rolling Hash**

- **Purpose:** Efficiently compare substrings or detect repeated string patterns.
- **Approach:** Calculate a hash for a substring and update it incrementally as the window moves.
- **Key Insight:** Avoid recalculating the entire substring hash for every new window.
- **Recognition Hint:** Repeated substrings, substring matching, duplicate sequences.
- **Common Mistake:** Assuming equal hashes guarantee equal strings. Hash collisions must be considered.
- **Complexity:** Often O(n + m) expected for pattern matching, but collision verification can increase the worst-case complexity.

**Problems:**

- 28 — Find the Index of the First Occurrence in a String
- 187 — Repeated DNA Sequences
- 1044 — Longest Duplicate Substring

# **5. Hashing Pattern Recognition Cheat Sheet**

| Problem requirement                      | Think about                    |
| ---------------------------------------- | ------------------------------ |
| Does an element exist?                   | Hash set                       |
| How many times does it occur?            | Frequency map                  |
| Find two values satisfying a target      | Complement lookup              |
| Find the previous occurrence             | Index mapping                  |
| Group equivalent elements                | Signature mapping              |
| Verify a one-to-one relationship         | Bidirectional mapping          |
| Find an unsorted consecutive sequence    | Hash set + sequence boundaries |
| Count subarrays with a target sum        | Prefix sum + hash map          |
| Find subarrays divisible by K            | Prefix sum + modulo            |
| Find longest or shortest valid substring | Sliding window + hashing       |
| Find top K frequent elements             | Frequency map + heap/buckets   |
| Insert, delete and random access         | Hash map + array               |
| Maintain cache recency                   | Hash map + doubly linked list  |
| Avoid repeated recursive computation     | Memoization                    |
| Compare repeated substring patterns      | Rolling hash                   |

# **6. Python Hashing Concepts**

| Concept              | What to remember                                                                      |
| -------------------- | ------------------------------------------------------------------------------------- |
| `set()`              | Stores unique, hashable elements.                                                     |
| `dict()`             | Stores key-value pairs.                                                               |
| `get()`              | Retrieves a value without raising KeyError for a missing key.                         |
| `setdefault()`       | Retrieves a value or inserts a default if the key is absent.                          |
| `defaultdict`        | Automatically creates default values for missing keys when accessed through indexing. |
| `Counter`            | Counts occurrences of hashable elements.                                              |
| `frozenset`          | Immutable, hashable set.                                                              |
| Tuple                | Hashable only when all its elements are hashable.                                     |
| List                 | Mutable and unhashable.                                                               |
| Set                  | Mutable and unhashable.                                                               |
| Dictionary           | Mutable and unhashable.                                                               |
| Union                | Elements present in either set.                                                       |
| Intersection         | Elements common to both sets.                                                         |
| Difference           | Elements in the first set but not the second.                                         |
| Symmetric difference | Elements present in exactly one of the sets.                                          |

### **Important complexity facts**

| Operation                      | Average time |
| ------------------------------ | ------------ |
| List membership                | O(n)         |
| Set membership                 | O(1)         |
| Dictionary key membership      | O(1)         |
| Dictionary value membership    | O(n)         |
| Constructing a set             | O(n)         |
| Iterating through a dictionary | O(n)         |
| Set union                      | O(n + m)     |
| Set intersection               | O(min(n, m)) |
| Counting frequencies           | O(n)         |

Remember that hashing a new string or tuple of length k can itself require O(k) work. O(1) hash table lookup does not necessarily mean processing arbitrarily large keys takes constant time.

# **7. Common Mistakes to Avoid**

- Checking membership repeatedly in a list instead of a set.
- Using a set when duplicate frequencies are important.
- Accessing missing dictionary keys without handling them.
- Using mutable objects as dictionary keys.
- Confusing dictionary key membership with value membership.
- Overwriting an index that must be preserved.
- Modifying a dictionary or set while iterating over it.
- Forgetting to initialize an empty prefix sum.
- Forgetting to remove zero-frequency keys in sliding window problems.
- Assuming hash tables guarantee O(1) worst-case complexity.
- Assuming matching hash values always mean matching objects.
- Using built-in function names such as `sum`, `dict`, `set` and `list` as variable names.

# **8. Important Hashing Interview Questions**

| Question                                              | Expected answer                                                                       |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Why is hashing O(1) on average?                       | The hash value helps locate the entry without searching the entire collection.        |
| Why can hashing become O(n)?                          | Excessive collisions may require examining multiple entries.                          |
| Can different objects have the same hash value?       | Yes, hash collisions are possible.                                                    |
| Can equal objects have different hashes?              | No, equal hashable objects must have equal hashes.                                    |
| Why cannot lists be dictionary keys?                  | Lists are mutable and unhashable.                                                     |
| Why use a set instead of a dictionary?                | When only existence matters and associated values are unnecessary.                    |
| What triggers rehashing?                              | Typically, the table reaching an implementation-specific occupancy threshold.         |
| Why use prefix sum hashing instead of sliding window? | Prefix sum hashing handles exact-sum problems even when negative numbers are present. |
| Why does RandomizedSet require an array?              | Arrays support efficient random indexed access.                                       |
| Why does LRU Cache require a doubly linked list?      | It supports efficient removal and repositioning of known nodes.                       |
| When is a frequency array better than a dictionary?   | When the key range is small, fixed and directly indexable.                            |
| Does hashing preserve sorted order?                   | No. Python dictionaries preserve insertion order, not sorted order.                   |

# **9. Hashing Mastery Checklist**

## **Revision progress**

## **0%**

0 of 16 concepts revised

Hash functions, collisions and load factor

Hash set membership lookup

Frequency counting

Complement lookup

Index mapping

Grouping and signature creation

Bidirectional mapping

Consecutive sequence detection

Prefix sum + hashing

Modulo + hashing

Sliding window + hashing

Frequency map + heap / bucket sort

Hash map + array

Hash map + doubly linked list

Memoization

Rolling hash

Reset revision

# **10. How to Think When Solving Unfamiliar Hashing Problems**

Gokul, since you mentioned that you struggle to start unfamiliar hashing problems, follow this mental framework before writing any code.

Understand the expected output

Identify the brute-force approach

Identify repeated searches or computations

What information can I store to avoid repeating this work?

**Hash Set**

Only existence matters

**Hash Map**

Associated information matters

Define the key, value, lookup and update conditions

Dry run → Edge cases → Complexity → Implementation

Before using a hash map, answer these five questions:

1. What information am I repeatedly searching for?
2. What should be my key?
3. What should be my value?
4. When should I check the hash table?
5. When should I update the hash table?

**Golden rule:** Hashing is not just about storing elements in sets and dictionaries. It is about storing useful information now so that you can avoid repeating expensive operations later.

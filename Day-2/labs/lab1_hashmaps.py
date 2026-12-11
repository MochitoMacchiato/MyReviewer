# Function 1: Brute Force
# def two_sum(nums, target):
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums) ):
#             if nums[i] + nums[j] == target:
#                 return [i, j]
#     return []

# print(two_sum([2,7,11,15], 9))      # [0, 1]


# Function 1: Optimized
# def two_sum(nums, target):
#     seen = {}
#     for i, n in enumerate(nums):
#         need = target - n
#         if need in seen:
#             return [seen[need], i]
#         seen[n] = i
#     return [] 

# print(two_sum([2,7,11,15], 9))         # [0, 1]
# print(two_sum([3,2,4], 6))             # [1, 2]

# --------------------------------------------------------------- #
# Function 2
# def contains_duplicates(nums):
#     seen = set()
#     for num in nums:
#         if num in seen:
#             return True
#         seen.add(num)
#     return False

# Test Cases
# print(contains_duplicates([1,2,3,4,5,1]))    # True
# print(contains_duplicates([]))               # False
# print(contains_duplicates([1]))              # False

# --------------------------------------------------------------- #
# Function 3
# def is_anagram(s, t):
#     if len(s) != len(t):
#         return False
#     s_counts = {}
#     t_counts = {}
#     for letter in s:
#         s_counts[letter] = s_counts.get(letter, 0) + 1
#     for letter in t:
#         t_counts[letter] = t_counts.get(letter, 0) + 1
#     if s_counts == t_counts:
#         return True
#     return False

# # Test Cases
# print(is_anagram("listen", "silent"))   # True
# print(is_anagram("rat", "car"))         # False

# --------------------------------------------------------------- #
# Function 4
# def group_anagrams(strs):
#     groups = {}
#     for str in strs:
#         key = tuple(sorted(str))
#         if key not in groups:
#             groups[key] = []
#         groups[key].append(str)
#     return list(groups.values())

# print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
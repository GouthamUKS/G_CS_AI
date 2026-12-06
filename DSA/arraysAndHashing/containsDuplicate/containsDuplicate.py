# 217. Contains Duplicate

"""

Given an integer array (nums), return true if any value appears at least twice in the array, and return False if every element is distinct.
Example 1:
Input: nums = [1,2,3,1] 
Output: true
Explaination: The element 1 occurs at the indices 0 and 3

"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()

        for x in nums:
            if x in seen:
                return True
            else:
                seen.add(x)
        return False

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2 ,3, 4], False),
        ([1, 1, 1, 3, 3, 4], True),
        ([0, -5, 10, -5], True),
        ([], False),
    ]

    for nums, expected in test_cases:
        actual = sol.containsDuplicate(nums)
        print(f"nums={nums} -> actual={actual}, expected={expected}, match={actual == expected}")


















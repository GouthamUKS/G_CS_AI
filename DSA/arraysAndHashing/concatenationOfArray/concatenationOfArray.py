"""
Given an integer array (nums) of length (n), you want to create an array (ans) of length (2n) where ans[i] == nums[i] and ans[i + n] == index [i] and i <= 0 <= n
Specifically ans is the concatenation of two nums array
"""

class Solution():
    def concatenationOfArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [0] * (2 * n)
        for i in range(n):
            ans[i] = nums[i]
            ans[i + n] = nums[i]
        return ans

if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([1, 2, 1], [1, 2, 1, 1, 2, 1]),       # Example 1
        ([1, 3, 2, 1], [1, 3, 2, 1, 1, 3, 2, 1]),  # Example 2
        ([5], [5, 5]),                         # Edge case: single element
        ([], []),                              # Edge case: empty array
    ]

    for i, (nums, expected) in enumerate(test_cases, start = 1):
        result = sol.concatenationOfArray(nums)
        assert result == expected, f"Test {i} failed: got{result}, expected{expected} "
        print(f"Test {i} passed: {nums} -> {result}")
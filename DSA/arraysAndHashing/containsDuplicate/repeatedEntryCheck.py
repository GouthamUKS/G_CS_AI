# Repeated Entry Check
"""
You receive an integer array (ids). Return True if any value appears at least twice in ids, and return False if every element is distinct.
Input: ids: lis[int]
"""

class Solution():
    def repeatedEntryCheck(self, ids: list[int]) -> bool:
        need = set()

        for value in ids:
            if value in need:
                return True
            else:
                need.add(value)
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

    for ids, expected in test_cases:
        actual = sol.repeatedEntryCheck(ids)
        print(f"ids={ids} -> actual={actual}, expected={expected}, match={actual == expected}")
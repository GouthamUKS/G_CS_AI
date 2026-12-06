# Pair Sum Lookup
"""
You receive an integer array(amounts) and an integer (goal). Return the indices of the two elements whose values add up to the goal
Assume each inpit has exactly one valid pair, you cannot use the same index twice, and may return the indices in any order.
Input: amounts: list[int], goal: int
output: list[int]
example 1 : amounts = [2, 7, 11, 15], goal = 9

"""

class Solution():
    def pairSumLookup(self, amounts, goal):
        seen = {}
        for i, a in enumerate(amounts):
            diff = goal - a # subtract with the amount not the index
            if diff in seen:
                return [seen[diff], i]
            seen[a] = i

if __name__ == "__main__":
    amounts = [2, 7, 11, 15]
    goal = 9

    print(Solution().pairSumLookup(amounts, goal))
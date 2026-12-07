"""
Given two string s and t, return true is t is an anagram of s and false otherwise.

Example 1:
input: s = "anagram", t = "nagaram"
output true

Example 2:
input: s = "rat", t = "car"
output = false

"""

class Solution():
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        counts: dict[str, int] = {}

        for char in s:
            counts[char] = counts.get(char, 0) + 1

        for char in t:
            if char not in counts:
                return False
            counts[char] -= 1
            if counts[char] < 0:
                return False
        return True

if __name__ == "__main__":
    sol = Solution()

    test_cases = {
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("", "", True),
        ("ab", "a", False),
        ("aacc", "ccac", False),
    }

    for s, t, expected in test_cases:
        actual = sol.isAnagram(s, t)
        print(f"s={s!r}, t={t!r} -> actual={actual}, expected={expected}, match={actual == expected}")
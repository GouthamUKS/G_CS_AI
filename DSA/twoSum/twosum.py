# Problem

"""
You are given an array of integers (nums) and an integer (target), return the indicies of two numbers such that they add up to the (target).
You may assume that each input would have exactly one solution and you may not use the same element twice.
You can return the answer in any order.

Example 1:

Input: nums= [2,7,11,15], target = 9
output: [0,1]

Explanation: 

The sum of num[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indicies are [0,1] are returned.

other test inputs:

Example 2:
Input: nums= [3,2,4], target = 6
output:[1,2]
Example 3:
Input: nums= [3,3], target = 6
output:[0,1]

Constraints:
- 2 <= nums.lenght <=10**4
- -10**9 <= nums[i] <=10**9
- -10**9 <= target <= 10**9
"""

class Solution():
    def twoSum(self, nums: list[int], target: int):
        memory = {} # initialise a hashmap in this case an empty dictionary.
        for index, number in enumerate(nums):
            difference = target - number # (need is x + y = target, x = target - y)
            if difference in memory: # if x is in dictionary
                return [memory[difference], index] # earlier index of x (difference), then current index of y
            memory[number] = index # save this number to return once y's index is found

nums = [2,7,11,15]
target = 9
print(Solution().twoSum(nums, target))

"""
How it works with the solution:
- memory maps {number: index}, e.g after index 0: memory = {2, 0},
- Equation = number + complement = target => complement = target - number.
- Index 0 (number = 2): complement = 9 - 2 = 7. Not in memory yet (first iteration) -> store
memory[2] = 0
- Index 1 (number = 7): complement = 9 - 7 = 2 . Recorded earlier in memory -> 
return [memory[2], 1] = [0, 1]

"""
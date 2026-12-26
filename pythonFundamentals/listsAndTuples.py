frame_rate = [23.976, 24, 25, 29.98, 29, 30]

print(frame_rate)
print(type(frame_rate)) # <class 'list'>
print(frame_rate[0], frame_rate[-1]) # 23.976 30

nums = [2, 4, 6, 8, 10]
print(nums[0])

nums[1] = 3 # replace
print(nums)
nums = nums[::-1]
print(nums) #[10, 8, 6, 3, 2]
print(nums[::-1]) #[2, 3, 6, 8, 10] it only prints but the previous one assigns the value the to it line 12
nums = nums[::-1]

for i in range(len(nums)):
    print(nums[i], "then", nums[i] + 1)
# """
# Tuple
# """

# Goutham = (27, "Msc Computer science", "Film Editor", "is_single")
# print(type(Goutham)) # <class 'tuple'>
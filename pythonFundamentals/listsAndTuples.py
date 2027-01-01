frame_rate = [23.976, 24, 25, 29.98, 29, 30]

print(frame_rate)
print(type(frame_rate)) # <class 'list'>
print(frame_rate[0], frame_rate[-1]) # 23.976 30

nums = [2, 4, 6, 8, 10]
print(nums[0])
print(nums[-1])

nums[1] = 3 # replace
print(nums)
nums = nums[::-1]
print(nums) #[10, 8, 6, 3, 2]
print(nums[::-1]) #[2, 3, 6, 8, 10] it only prints but the previous one assigns the value the to it line 12
nums = nums[::-1]

for i in range(len(nums) - 1):
    print(nums[i], "then", nums[i] + 1)

k = 2
print(nums[k::]) # [6, 8, 10]

nums2 = [2, 4, 6, 8, 10]
print(nums2) # [2, 4, 6, 8, 10]
nums2[0], nums2[3] = nums2[3], nums2[0]
print(nums2) # [8, 4, 6, 2, 10]
nums2[0] = 2
print(nums2) # [2, 4, 6, 2, 10]

print([nums2[i:i + 2] for i in range(0, len(nums2), 2)]) # [[2, 4], [6, 2], [10]] rotate by 2

nums2 = [2, 4, 6, 8, 10]
k = 2
print(nums2[-k:] + nums2[:-k]) # [8, 10, 2, 4, 6]

nums3 = [5, 1, 2, 3, 4].sort()
print(nums3) # None

def sorting():
        nums = [5, 1, 2, 3, 4]
        nums.sort()
        return nums # [1, 2, 3, 4, 5]
        # for i, n in enumerate(nums):
        #     return i, nums
        # for i, n in enumerate(nums):
        #       if i <= len(nums):
        #         return i
        # for n in range(len(nums)):
        #       return nums[n]
        
sorting()
print(sorting()) # [1, 2, 3, 4, 5]

nums4 = [5, 1, 2, 3, 4]
# for i in range(1, 5):
#      print(i)



 # range also include start, stop, step
# """
# Tuple
# """

# Goutham = (27, "Msc Computer science", "Film Editor", "is_single")
# print(type(Goutham)) # <class 'tuple'>
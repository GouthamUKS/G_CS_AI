"""
An array is a collection of items of the same variable type that are stored at contiguous memory locations.
"""
# In Python, all types of lists are created same way
"""
Also lists can have different data types and can allow duplicate calues
"""

import array as arr

frame_rates = arr.array("d", [23.976, 24.00, 25.00, 29.98, 30.00])

print(type(frame_rates))
for d in frame_rates:
        print(d) # If you want it print in one line then use print('d', end=" ")
    

multiples_of_ten = arr.array('i', [10, 20, 30, 40, 50])

print(type(multiples_of_ten))
for i in multiples_of_ten:
    print(i)


checking = ('i', [1, 2, 3, 4, 5])
print(type(checking))
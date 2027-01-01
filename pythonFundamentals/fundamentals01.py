# The first thing anyone would want to do with a language
# Print Function

print("Hello, World!")

print("      *       ")
print("     * *       ")
print("    *   *       ")
print("   *     *      ")
print("  *********       ")

print("  /\\ ")
print(" /  \\ ")
print("/____\\")
print("| [] |")

# Use \\ twice to get it once since it's a built in key
# Python data types:
# print("\") - this still runs but shows an error
print("\\") 

print("*" * 10) # prints * 10 times (variable * n)

"""
New lines and joining lines
"""

print("Manjula, \n Goutham") # \n is used to print in new line
print("Manjula", end = " ") # use end = "" to keep the output in a single line add space between " ".
print("Goutham") #because of the previous end = " " this line gets printed with the previous line

# Data Type
name = "Goutham" # This is a string, keyword = str
age = 27 # This is an integer, keyword = int
height = 5.8 # This is a float, keyword = float
is_single = True # This is a boolean, keyword = bool

print(name, "is", age )
print(age)
print(type(name))
print(name, "is", height,"Ft tall")
print(f"{name} is {height}Ft tall") # used F string to remove space
print(is_single)

print(f"{name} is {age} years old")

# values in variables can change
Goutham = 26
Goutham = Goutham + 1  
Goutham -= 2
print(Goutham)

a = "milk"
b = "banana"

a, b = b, a

print(a, b)

print(0.1 + 0.2) # 0.30000000000000004

print(int(0.1 + 0.2)) # 0

age_text = "27"
new_age = int(age_text) + 1 # if 27 is a word python raises value error
print(new_age)

# print("I am " + 27) you can't add sting to int
print("I am", 27)
# However you can
print("I am " + str(27))



# # Let's write a function with input

# def person():
#     name = "Goutham" # This is a string, keyword = str
#     age = 27 # This is an integer, keyword = int
#     height = 5.8 # This is a float, keyword = float
#     is_single = True # This is a boolean, keyword = bool
#     while True:
#         print(f"{name} is {age} years young.")
#         answer = input("is Goutham single? y/n ").strip().lower()
#         if answer == "y":
#             if is_single:
#                 print("Correct")
#                 break
#             else:
#                 print("Wrong")
#         elif answer == "n":
#             if not is_single:
#                 print("Correct")
#                 break
#             else:
#                 print("Wrong! Try again")
#         else:
#             print("wrong, try y or n")    
#         # break
# person()


"""
a dictionary inside a list
"""
movies_list = [
    {"title": "dark knight", "year": 2008},
    {"title": "interstellar", "year": 2014},
]

print(movies_list[0]["title"])

"""
single dictionary
"""

movies_list = {
    "dark knight": 2008,
    "interstellar": 2014
    }


print(movies_list["dark knight"])

# Input Output module

# age, name, grade = input("enter your age, name, grade: ").split()

# age = int(age)
# name = name
# grade = grade

# print("your age:", age)

# print("your name:", name)


# print("your grade:", grade)
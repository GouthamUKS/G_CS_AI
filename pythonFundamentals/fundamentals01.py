# The first thing anyone would want to do with a language
# Print Function

print("Hello, World!")

# Python data types:

# String

name = "Goutham" # This is a string, keyword = str
age = 27 # This is an integer, keyword = int
height = 5.8 # This is a float, keyword = float
is_single = True # This is a boolean, keyword = bool

print(name)
print(age)
print(type(name))
print(height)
print(is_single)

print(f"{name} is {age} years old")

# # Let's write a function

def person():
    name = "Goutham" # This is a string, keyword = str
    age = 27 # This is an integer, keyword = int
    height = 5.8 # This is a float, keyword = float
    is_single = True # This is a boolean, keyword = bool
    while True:
        print(f"{name} is {age} years young.")
        answer = input("is Goutham single? y/n ").strip().lower()
        if answer == "y":
            if is_single:
                print("Correct")
                break
            else:
                print("Wrong")
        elif answer == "n":
            if not is_single:
                print("Correct")
                break
            else:
                print("Wrong! Try again")
        else:
            print("wrong, try y or n")    
        # break
person()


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

age, name, grade = input("enter your age, name, grade: ").split()

age = int(age)
name = name
grade = grade

print("your age:", age)

print("your name:", name)


print("your grade:", grade)
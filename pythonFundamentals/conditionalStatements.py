"""
Conditional statements allow programs to make decisions whether they are true or false
"""

x = 8

if x > 10:
    print("Greater")
elif x < 10:
    print("Present")
else:
    print("notfound")


"""
Types of Conditional Statements
"""

"""
If Statement

Only if statement
"""
x = 10
if x > 8:
    print("x is greater than 8")

# No output if the condition is false, Change variables and try

"""
If else Statement
"""
x = 10
if x < 8:
    print("x is lesser than 8")
else:
    print("x is greater than 8")


"""
If-else-If condition
"""
age = 25

if age > 25:
    print("you are old")

elif age == 25:
    print("Ohh! quaterly life crisis")
else:
    print("you are still young")

"""
switch conditional statement
"""
fps = 24

match fps:
    case 24:
        print("Film")
    case 25:
        print("television")
    case 30:
        print("maybe social media")

"""
let's try a conditional statement with user input
"""

fps_input = input("Enter the frame rate: ")

try:
    fps = int(fps_input)
except ValueError:
    print("Please enter a valid number")
else:
    match fps:
        case 24:
            print("Film")
        case 25:
            print("television")
        case 30:
            print("maybe social media")

"""
Nested if
"""

fps = 24
motion_blur = True

if fps == 24:
    if motion_blur:
        print("Absolute Cinema")
    else:
        print("Video")
else:
    print("Might be a non film format")

"""
Ternary expression
"""

a = 10

print("a is positive" if a > 0 else "a is not positive")

"""
Nested ternary expression
"""

x = 0
print("x is positive" if x > 0 else (
    "x is not positive" if x < 0 else "x is zero"))

"""
Avoid ternary conditional statements in production code. it's not easily readable
"""
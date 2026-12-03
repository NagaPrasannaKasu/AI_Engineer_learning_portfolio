"""
Python has four main data types you’ll use constantly:

    Numbers for counting and calculations
    Text for words and messages/Strings
    True/False for decisions/booleans

Each type has its own rules and abilities.
"""
#NUMBERS
# Numbers can do math
total = 10 + 5  # 15

# Strings combine differently  
name = "Hello" + "World"  # "HelloWorld"

# Can't mix without converting
# age = "25" + 5  # Error!
age = int("25") + 5  # 30 (converted string to number)


# Check different types()
print(type(42))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type("Hello"))     # <class 'str'>
print(type(True))        # <class 'bool'>

# Check variables
age = 25
name = "Alice"
print(type(age))         # <class 'int'>
print(type(name))        # <class 'str'>

#Integers
age = 25
score = -10

#Floats
price = 19.99
temperature = -5.5
pi = 3.14159

#math operations
# Addition and subtraction
total = 10 + 5     # 15
change = 20 - 7    # 13

# Multiplication and division
area = 6 * 4       # 24
half = 10 / 2      # 5.0 (always returns float)

# Powers
squared = 5 ** 2   # 25
cubed = 2 ** 3     # 8
print(squared)
print(cubed)

#Integer vs Float division
# Regular division (always float)
result = 10 / 3    # 3.333...
print(result)

# Integer division (rounds down)
result = 10 // 3   # 3


# Wrong
million = 1,000,000  # Creates a tuple, not a number!

# Right
million = 1000000    # Hard to read
million = 1_000_000  # Python style


#STRINGS

# Strings are text - any characters inside quotes. 
# Python doesn’t care if you use single or double quotes

name = "Alice"
message = 'Hello, World!'

# Single quotes
first = 'Python'

# Double quotes  
second = "Python"

# Triple quotes for multiple lines
paragraph = """This is
a multi-line
string"""

#combined strings
first_name = "John"
last_name = "Doe"

# Concatenation
full_name = first_name + " " + last_name
print(full_name)  # John Doe

# Repetition
stars = "*" * 5
print(stars)  # *****


#string length
message = "Hello"
print(len(message))  # 5

empty = ""
print(len(empty))    # 0

#converting to string
age = 25
message = "I am " + str(age) + " years old"
print(message)  # I am 25 years old

# Or use f-strings (we'll learn more later)
message = f"I am {age} years old"


#BOOLENS

#Booleans are the simplest data type - they can only be True or False

is_logged_in = True
is_admin = False
has_permission = True

#creating booleans
# Direct assignment
is_ready = True

# From comparisons
age = 18
can_vote = age >= 18  # True
print(can_vote)

score = 75
passed = score > 60   # True
print(passed)


#comparision operations
age = 25

# Equality
print(age == 25)     # True - equals
print(age != 30)     # True - not equals

# Greater/Less than
print(age > 20)      # True - greater than
print(age < 30)      # True - less than
print(age >= 25)     # True - greater or equal
print(age <= 25)     # True - less or equal


#Mistakes
# Wrong
#is_ready = true   # NameError!
#is_done = TRUE    # NameError!

# Right
is_ready = True
is_done = False

# Wrong - this assigns, not compares!
#if is_logged_in = True:
#    print("Welcome")

# Right - but redundant
if is_logged_in == True:
    print("Welcome")
    
# Best - booleans are already True/False
if is_logged_in:
    print("Welcome")
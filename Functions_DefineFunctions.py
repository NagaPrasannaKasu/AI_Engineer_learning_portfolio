#Functions
#Create reusable blocks of code

"""
Building with functions:
Functions are reusable blocks of code that do specific tasks. Instead of writing the same code multiple times, you write it once as a function and call it whenever needed. Think of functions like:

    A recipe you can follow multiple times
    A machine that takes input and produces output
    A named shortcut for complex operations

"""

"""
Why use functions?
Don’t repeat yourself: Write code once, use it many times
Stay organized: Break complex programs into smaller pieces
Fix bugs easier: Change code in one place, affects everywhere
Test your code: Test each function separately
"""

"""
You will learn

Defining functions
parameters
Return values
"""

#first function
def greet():
    print("Hello, world!")
    print("Welcome to Python!")

# Call the function
greet()


#Function syntax
def function_name():
    # Code goes here
    # Must be indented
    pass

"""
Key parts:

    def - keyword that creates a function
    Function name followed by parentheses ()
    Colon : to start the function body
    Indented code block (the function body)

"""

#calling functions
def say_goodbye():
    print("Goodbye!")
    print("See you later!")

# Call it multiple times
say_goodbye()
say_goodbye()
say_goodbye()


#Function with logic
def check_weather():
    temp = 25
    if temp > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

check_weather()

#Variable scope:local vs global
#variables in Python have a scope - where they can be accessed and used.

#Local variables
#Variables created inside a function only exist within that function:
def calculate_price():
    price = 100
    tax = price * 0.1
    print(f"Total: {price + tax}")

calculate_price()  # Total: 110

# This fails - price doesn't exist outside the function
#print(price)  # NameError: name 'price' is not defined

#Global variables
#Variables created outside functions can be accessed anywhere:
discount_rate = 0.15  # Global variable

def apply_discount(price):
    discount = price * discount_rate  # Can read global variable
    return price - discount

result = apply_discount(100)
print(result)  # 85.0


#Modify global variables
#To change a global variable inside a function, use the global keyword:
counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
print(counter)  # 2

#best practice: use parameters and returns
# Bad - using global variable
total = 0

def add_to_total(amount):
    global total
    total += amount

# Good - using parameters and return
def add_amounts(current_total, amount):
    return current_total + amount

total = 0
total = add_amounts(total, 10)
total = add_amounts(total, 20)
print(total)  # 30
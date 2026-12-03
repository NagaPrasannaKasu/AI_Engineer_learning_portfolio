
"""
Organizing code

Split code into reusable functions

Why organize your code?
As your scripts grow, they become harder to read and maintain. The solution? Split your code into functions and separate files. Benefits:

    Reusable - Write once, use many times
    Readable - Main script stays simple and clear
    Testable - Easy to test individual functions

"""

#Creating helper functions
#create simple helper function for sales analysis

def calculate_total(quantity, price):
    """Calculate total for a single item"""
    return quantity * price

def format_currency(amount):
    """Format number as currency"""
    return f"${amount:,.2f}"


total = calculate_total(10, 34)
print(total)
#now updated the analyzer.py
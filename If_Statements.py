#Make decisions based on conditions

"""
ATM: IF password correct, THEN allow access
Apps: IF user clicks button, THEN perform action
Weather app: IF temperature < 0, THEN show snow icon
Games: IF health = 0, THEN game over
"""

#Basic If-statement
age = 18

if age >= 18:
    print("You can vote!")
    print("You're an adult")

#If-else statement

temperature = 25

if temperature > 30:
    print("It's hot!")
else:
    print("Nice weather!")

#If-elif-else chains
#for multiple conditions

score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

#Multiple conditions
#combine conditions with and,or,not

age = 25
has_license = True
weekend = True
holiday = True
raining = True

# Both must be True
if age >= 18 and has_license:
    print("You can drive!")

# At least one must be True
if weekend or holiday:
    print("No work today!")

# Reverse the condition
if not raining:
    print("Let's go outside!")


#Nested if statements
#put if statements inside other if statements
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")
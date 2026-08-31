print("hello world")
import random
# Hashtags in python can be used for line comments
# This will not be run or interpreted by python

# Our first variable
first_name = "Bill" #Note this is a string.  It is surrounded with quotes ""
print(first_name)
sport = "Cross Country"

# fstrings - allow you to embed variables into strings
# print(f"")
print(f"{first_name} likes {sport}")

# int (or integer) demo:
age = 100
# "Bill likes cross country and he is 100 years old"
print(f"{first_name} likes {sport} and is {age} years old.")

# float (decimal numbers)
gpa = 1.89
print(f"Unfortunatly {first_name}'s gpa is {gpa}")

# Booleans (true/false)
allowed_to_play = True
print(f"{first_name} is allowed to play: {allowed_to_play}")

# demo of an if statement!
if allowed_to_play:
    print(f"{first_name} is allowed to play! Huzah!")
else:
    print(f"{first_name} cannot play.  What a bum.")
triangele_or_square = random.random()
if triangele_or_square < 0.5:
    triangele_or_square = True
else:
    triangele_or_square = False
if triangele_or_square:
    print("""
      .
     . .
    . . .
   . . . .
  . . . . .
    """)
else:
    print("""
. . . . .
. . . . .
. . . . .
. . . . .
""")
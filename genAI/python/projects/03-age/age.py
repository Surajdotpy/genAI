

# Project: Age and Voting Checker

# 1. Ask for the inputs. input() gives text, so int() makes them whole numbers.
name = input("Your name: ")
birth_year = int(input("Year you were born: "))
current_year = int(input("Current year: "))

# 2. Calculate the age (approximate, because we ignore the month).
age = current_year - birth_year

# 3. Print the age.
print(f"Hello {name}, you are about {age} years old.")
print(age)

# 4. Decide: can this person vote? The voting age is 18.
if age >= 18:
    print("You can vote.")
else:
    #years_left = 18 - age
    print("you can't vote")



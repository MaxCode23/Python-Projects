#Import current date
from datetime import datetime

# User inputs name and age
name = input("Enter your name: ")
age = int(input("Enter how old you will be this year: "))

# Current year variable pulling the current date for value
current_year = datetime.today().year

# Birth year formula
year = current_year - age

print(f"Hello {name}! You were born in {year}.")
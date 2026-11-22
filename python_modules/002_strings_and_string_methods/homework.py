# Useful links
"""
# W3 python reference
https://www.w3schools.com/python/python_reference.asp
# W3 string formatting table
https://www.w3schools.com/python/python_string_formatting.asp
"""

# Tasks

"""
TASK 1: The Receipt Formatter
1. Clean up `raw_item_name` by removing extra spaces and converting it to Title Case.
2. Calculate the total cost (`price * quantity`) and round it to 2 decimal places.
3. Print a summary message: "You bought 3 Coffee Mug(s) for a total of $37.5."
"""

raw_item_name = "   coffee mug  "
price = 12.5
quantity = 3

# Write your code below:


"""
TASK 2: Username Generator
Generate a suggested username by combining:
- The first 3 letters of `first_name`
- The first 3 letters of `last_name`
- The last 2 digits of `birth_year`
Ensure the final username is completely lowercase (e.g., "alismi04") and print it.
"""

first_name = "Alice"
last_name = "Smith"
birth_year = "2004"

# Write your code below:


"""
TASK 3: Loud or Quiet?
Analyze the `sentence` variable and store three boolean (True/False) results:
1. `is_all_caps`: Is the sentence completely uppercase?
2. `has_exclamation`: Does the sentence end with "!"?
3. `mentions_python`: Does the sentence contain the word "python" (case-insensitive)?
Print all three boolean variables with descriptive labels.
(methods: .isupper(), .endswith(), .find())
"""

sentence = "I am learning PYTHON right now!"

# Write your code below:


"""
TASK 4: Simple Password Validator
Check if `password` meets both security rules:
1. It is at least 8 characters long.
2. It is NOT equal to "password123" (case-insensitive).
Print "Password accepted" if both pass; otherwise, print which specific rule failed.
"""

password = "Password123"

# Write your code below:



"""
TASK 5: Even, Odd, or Decimal?
Classify the string stored in `raw_number`:
1. If it contains a decimal point ("."), convert it to a float and print "Decimal number".
2. Otherwise, convert it to an integer and check if it is "Even" or "Odd" using %.
"""

raw_number = "42"

# Write your code below:



"""
TASK 6: Email Domain Checker
Validate `email` and classify its domain:
1. If it does NOT contain both "@" and ".", print "Invalid email format."
2. If valid and ends with ".edu", print "Student/Academic account".
3. If valid and ends with ".gov", print "Government account".
4. Otherwise, print "Standard account".
"""

email = "alex.chen@university.edu"

# Write your code below:



"""
TASK 7: Temperature Converter
Convert `temp_value` based on `unit` ("C" for Celsius, "F" for Fahrenheit):
- Clean `unit` so lowercase letters ("c", "f") and accidental spaces still work.
- If Celsius, convert to Fahrenheit: (C * 9/5) + 32
- If Fahrenheit, convert to Celsius: (F - 32) * 5/9
- If `unit` is anything else, print "Invalid unit entered."
Round the converted result to 1 decimal place and print it.
"""

temp_value = 25.0
unit = " c "



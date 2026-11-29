# # empty = {}
# # empty = dict()

# # print(type(empty))

# student = {
#     "name": "Jack",
#     "surname": "Smith",
#     "age": 20,
#     "is_married": True,
#     "courses": [
#         "Art",
#         "Math",
#         "History"
#     ],
#     "info": {
#         "height": 180,
#         "weight": 90,
#         "eye_color": "blue",
#         "dasdas": [
#             "1", "2", "3"
#         ]
#     },
#     "name": "Bob",
# }

# print(student["info"]["height"])
# print(student["courses"][1])

# # print(student["phone"])
# # print(len(student))
# # print(student.get("phone", "undefined"))

# # student['name'] = "Simon"
# # student['phone'] = '555-555-5555'

# # student.update(name="Simon", phone="555-555-5555")
# student.update({"name": "Simon", "phone":[ "555-555-5555", "555-777-5555"]})

# deleted = student.pop("name")
# del student["phone"]
# print(deleted)
# print(student)

# print(student.keys())
# print(student.values())
# print(student.items())

# # x = [["name", "Jack"], ["surname", "Smith"]]
# # print(dict(x))

# x = {
#     1: "int_key",
#     0.23: "float_key",
#     (1, 2): "tuple_key"
# }

# from pprint import pp

# pp(student)


# print(True and True)
# print(False or True)

# # print((False and False or True) and (True or False))

# print(not True)

# x = -10

# y = x ** 2 if x > 0 else x ** 3
# print(y)

names = ["Jack", "Mary", "Sam", "Simon", "Sarah"]

# for name in names.copy():
#     if len(name) > 4:
#         names.remove(name)

# print(names)

# people = [("Sarah", 20), ("Jack", 40), ("Mary", 39)]

# for person in people:
#     print(f"{person[0]} is {person[1]} years old.")


# for name, age in people:
#     print(f"{name} is {age} years old.")


# for num1 in range(10):  # 10 loops
#     for num2 in range(10): # 10 x 10 loops = 100
#         for num3 in range(10):  # 100 x 10 loops = 1000
#             print(num1, num2, num3)

# x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# y = [10, 20, 30, 40, 50, 60, 70, 80, 90]


# 0-100
# Если число делится на 3 без остатка, вывести число и FIZZ
# Если число делится на 5 без остатка, вывести число и BUZZ
# Если число делится на 3 и 5 без остатка, вывести число и FIZZBUZZ

# *
# Если число делится на 7 без остатка, вывести число и BANG
# 3 5 7 - FIZZBUZZBANG, 5 7 - BUZZBANG

# for num in range(101):
#     if num % 3 == 0 and num % 5 == 0:
#         print(num, "FIZZBUZZ")
#     elif num % 3 == 0:
#         print(num, "FIZZ")
#     elif num % 5 == 0:
#         print(num, "BUZZ")


# for num in range(200):
#     phrase = ""
#     if num % 3 == 0:
#         phrase += "FIZZ"
#     if num % 5 == 0:
#         phrase += "BUZZ"
#     if num % 7 == 0:
#         phrase += "BANG"
#     if phrase:
#         print(num, phrase)

# condition = True

# while condition:
#     idcode = input("Enter Estonian national ID: ")
#     if idcode.lower() == "exit":
#         quit()
#     if idcode.isdigit():
#         if len(idcode) == 11:
#             print(idcode, "OK")
#             condition = False
#         else:
#             print(idcode, "NOK1")
#     else:
#         print(idcode, "NOK2")


# current_try = 1
# max_tries = 5

# while current_try <= max_tries:
#     print(f"Try {current_try}")
#     current_try += 1


# for letter in "python":
#     if letter == "h":
#         continue
#     if letter == "n":
#         break
#     print(letter)

idcode = "1231231212"

try:
    int(idcode)
    # 5 / 0
    if len(idcode) != 11:
        raise UserWarning
except ValueError:
    print("ID code has forbidden symbols. Use numbers only!")
except ZeroDivisionError:
    print("You cannot divide by 0")
except Exception:
    print("Incorrect length, must be 11 digits long")
else:
    print("ALL good")
finally:
    print("GOOD BYE")

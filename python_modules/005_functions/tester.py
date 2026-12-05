# def say_hello(name, surname):
#     print(f"Hello {name} {surname}!")


# say_hello("Roman", "Kutselepa")
# say_hello("Jack", "Smith")
# say_hello("Sarah", "Gold")


# def sqrt(number):
#     return number ** 0.5


# x = sqrt(144)
# print(x)

# print(sqrt(144))


# def check_even(number):
#     return number % 2 == 0


# print(check_even(100))
# print(check_even(99))


# def sample(a, b, c):
#     print(a)
#     print(b)
#     print(c)



# sample(10, 20, 30)


# def sum_all_numbers(a, b, c=0):
#     print(a + b + c)


# sum_all_numbers(10, 20, 30)


# def many_values(*args, a, b=0):
#     print("A", a)
#     print("B", b)
#     print(args)


# many_values(10, 20, 30, 40, 50, 60, 70, 10, a="hello")


# def many_kw_values(a, *args, b=0, **kwargs):
#     print('A', a)
#     print('B', b)
#     print(args)
#     print(kwargs)


# many_kw_values(10, 20, 100, 200, 300, 400, b=10, name="Jack", surname="Smith", eye_color="green")

# from typing import Any, Optional

# def say_hello(
#         name: str,
#         number: int | float,
#         gifts: list[str],
#         person_dict: dict[str, Any],
#         age: Optional[int] = 0) -> None:
#     print("Hello " + name)
#     print(number ** 2)
#     for gift in gifts:
#         print(gift)


# say_hello()

# name: str = "Jack"

# print(name)


# def say_hello(name: str) -> None:
#     if name:
#         print("Hello", name)
#     return

# print(say_hello(""))


# a, b, c = 10, 20, 30
# def sample():
#     global c
#     c = 500
#     print("local", a, b, c)

# sample()
# print("global", a, b, c)

# import time

# def wrapper(fn: function):
#     print("Starting...")
#     time.sleep(1)
#     fn()
#     time.sleep(1)
#     print("Stopping...")
#     time.sleep(1)

# def some_process():
#     print("Processing...")

# wrapper(some_process)


# import helpers as h

# print(h.double(100))
# print(h.PI)

# from helpers import PI as PI_NUM, double as dbl
# from .helpers import PI, double

# x = 10

# print(PI)
# print(double(100))

x = [(4, 6), (1, 8), (7, 3), (3, 4), (4, 5)]
courses = ["Math", "Physics", "geography", "art"]


# def sorter(val):
#     return val[1]


# x.sort(key=sorter)
# print(x)

# def sorter(course):
#     return course.lower()

# courses.sort(key=sorter)
# courses.sort(key=lambda course: course.lower())
# print(courses)

# a = lambda name, surname="", *args: print(f"HELLO {name.upper()}")


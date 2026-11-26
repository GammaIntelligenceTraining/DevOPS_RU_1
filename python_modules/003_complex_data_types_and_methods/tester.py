# empty = []
# empty = list()

# print(type(empty))

# variable = "WORLD"

# filled_list = [1000, 123.32, "Hello", variable, [1, [10, [100, 200, 300], 30, 40], 3], True]

# print(len(filled_list))
# print(filled_list[4][1][1][1])
# print(filled_list[-1])
# print(filled_list[1])

# print(filled_list[0:0])

# print(filled_list[::-1])

courses = [
    "literature",
    "History",
    "Math",
    "Art",
    "English",
    "Programming",
    "Math",
    "estonian",
    "123",
]
# courses[1] = "Physics"
# courses.append("Literature")
# print("Before insert", courses[4])
# courses.insert(1, "Spanish")
# print("After insert", courses[4])

# courses.extend(["Physics", "Literature"])

# if "Math" in courses:
#     courses.remove("Math")
# deleted = courses.pop()
# print(deleted)

# print(courses)

# a, b, c = [1, 2]
# print(a, b, c)

# print(*courses)

# a, *b, c = courses
# print(a, b, c)

# courses.sort()
# courses.reverse()
# print(courses[::-1])


# print(min(courses))
# print(max(courses))
# print(sum([1, 2, 3, 4, 5, 6, 7]))

# print(max("World"))

# courses_str = ", ".join(courses)
# print(courses_str)

# text = "Hello people of planet Earth. Are you ok?"
# text_lst = text.split(". ")
# print(text_lst)
# print(courses)

# print(courses.index("Math", 3))
# print(courses.count("Math"))

# print([1, 2, 3] + [4, 5, 7])

# a = [1, 2, 3]  # \23d2
# b = a.copy()
# a.append(4)
# b.append(5)

# print('A', a)
# print('B', b)

# empty = ()
# empty = tuple()
# print(type(empty))

# tup = (1,)
# print(type(tup))


# courses = (
#     "literature",
#     "History",
#     "Math",
#     "Art",
#     "English",
#     "Programming",
#     "Math",
#     "estonian",
#     "123",
# )
# print(id(courses))

# courses = list(courses)
# print(id(courses))
# courses.append("Art")
# courses = tuple(courses)
# print(id(courses))

# empty = {1}
# print(type(empty))

courses = {"Math", "Art", "Programming", "Physics", "Math"}
numbers = {1, 2, 3, 4, 5, 6, 12, 24, -10}
print(numbers)

# courses = list(set(courses))
# print(courses)

# courses.add("English")
# courses.update({"Estonian", "Spanish"})

# courses.remove("English")
# deleted = courses.pop()
# courses.discard("English")
# print(deleted)

# print(courses)

# print(courses.union({4, 5, 6}))


# courses1 = {"Math", "Art", "History", "English"}
# courses2 = {"Math", "Physics", "Chemistry", "Art"}

# print(courses1.intersection(courses2))

# print(courses1.difference(courses2))
# print(courses2.difference(courses1))

# print(courses1.symmetric_difference(courses2))

# print({"Math", "Art"}.issubset(courses2))
# print(courses2.issuperset({"Math", "Art"}))


# names = ["Jack", "Simon", "Sarah", "Bob", "Henry"]

# for name in names:
#     # if len(name) > 4:
#     #     print("LONG", name)
#     # else:
#     #     print("SHORT", name)
#     print("Hello", name)

# people = [("Sarah", "Connor", 1000), ("Bob", "Smith", 2000)]

# for person in people:
#     print(f"Hello {person[0]} {person[1]}. Your salary is {person[2]}")


# people = ["Sarah", "Bob", "Jack", "Samantha"]

# short = []
# long = []

# for person in people:
#     if len(person) > 4:
#         long.append(person)
#     else:
#         short.append(person)

# print(short, long)


# for num in range(0, 10000):
#     print(num ** 2)

x = [1, 2, 3, 4, 5, 6, 7, 8]
y = [10, 20, 30, 40, 50, 60, 70, 80]


for index in range(len(x)):
    print(x[index] * y[index])

# for num1 in x:  # 8
#     for num2 in y:  # 8 x 8
#         print(num1 * num2)
string_sample1 = "Hello world world"
                 #0123456789.......
string_sample2 = "fiRsT LettEr Is LOWErCASE"
string_sample3 = "  ***  ! extra whitespace string ** !     "
string_sample4 = "der fluß"


# print(len(string_sample1))
# print(type(len(string_sample1)))

# # [START:END:STEP]
# print(string_sample1[0])
# print(string_sample1[16])
# print(string_sample1[-1])

# print(string_sample1[6:11])
# print(string_sample1[:11])
# print(string_sample1[-3:])

# print(string_sample1[6::2])
# print(string_sample1[::-1])

# print(string_sample2.upper())

# print(string_sample4.lower())
# print(string_sample4.casefold())
# # print(string_sample1[6:11].upper()[0].lower())

# print(string_sample2.capitalize())
# print(string_sample2.title())

# print(string_sample3.strip(" !*"))

# print(string_sample1.replace("world", "planet", 1))
# print(string_sample1.replace("Hello", "").strip().upper())

# print(string_sample1.count("world", 8, 15))
# print(string_sample1.find("world", 7, 15))

# escape theese characters ' " \
# text = "that\'s My favourite book \"Metro 2033\""
# path = "C:\\Users\\Roman"
# print(text)
# print(path)

# sample = """asddas as

#             asdasd
#                         sadasd
#                                         asds"""
# print(sample)


# print("hello" + "world")
# print("hello", "world", 123, True, None)

# print("hello", 123, True, sep="", end="")
# print("NEXT LINE")


# salary = 1500
# text = "Johns salary is {0} {1} {0}"
# print(text.format(salary, True))

# product = "computer"
# price = 1000
# # text = "This {product} costs {price:.2f}$."
# # print(text.format(product=product, price=price))


# print(f"This {product.upper()} costs {price:.2f}$")
# print(r"C:\need\User")

# # Formated string used in Python 2
# x = 12231.3456789
# y = 131.1314
# print('The value of x is %.4f' % x)
# print('The value of y is %.2f' % y)

# emp_name = 'John'
# emp_age = 30
# emp_salary = 1500

# emp_string = 'Hi, my name is %(name)s I am %(age)s old. My salary is %(salary).2f' % {'name': emp_name, 'salary': emp_salary, 'age': emp_age}
# print(emp_string)

# byte_string = b'\xcf\x84o\xcf\x81\xce\xbdo\xcf\x82'
# print(byte_string.decode("UTF16"))

# text = "Hello world"
# print(text.encode("utf16"))

# x = 0

# if x > 0:
#     print("X is greater than 0")
# elif x < 0:
#     print("X is less than 0")
# else:
#     print("X is 0")


# print("Good bye")


# x = 30

# if x > 0:
#     print("X is greater than 0")
# if x > 50:
#     print("X is greater than 50")
# if x == 100:
#     print("X is equal to 100")


idcode = "38803160272"

if len(idcode) == 11:
    print("OK")
else:
    if len(idcode) < 11:
        print("Too short")
    else:
        print("Too long") 
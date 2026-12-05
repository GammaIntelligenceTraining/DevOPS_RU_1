# def say_hello():
#     # print("Hello world!")
#     return "Hello world!"

# greeting = say_hello()

# print(greeting)


# def calculate_tax_without_return():
#     item_price = 100
#     tax = item_price * 0.24
#     return tax

# price_tax = calculate_tax_without_return()

# print(price_tax + 100)


# print(item_price, tax)

# def format_kpi_card():
#     metric_label = "Net Revenue"
#     amount = 54200.75
#     card = f"[{metric_label.upper()}]: {amount:,.2f}$"
#     return card


# kpi_output = format_kpi_card()

# print(kpi_output)


# def clean_single_price():
#     raw_text = "    $1,250.00    "
#     cleaned = raw_text.strip().replace('$', '').replace(',', '')
#     numeric_price = float(cleaned)
#     return numeric_price


# clean_val = clean_single_price()
# print(type(clean_val))
# print(clean_val)


# def calculate_tax(item_price, tax_rate):
#     print(f"Price: {item_price}")
#     print(f"Tax rate: {tax_rate}")
#     return item_price * tax_rate


# bill_tax = calculate_tax(tax_rate=0.24, item_price=599)
# bill_tax = calculate_tax(0.24, 599)
# print(bill_tax)


# def calculate_margin(revenue, cost):
#     return (revenue - cost) / revenue


# print(f"Correct: (rev=100, cost=60): {calculate_margin(100, 60)}")
# print(f"Swaped: (rev=60, cost=100): {calculate_margin(cost=60, revenue=100)}")


# def compute_sales_tax(price, new, tax_rate=0.24):
#     return price * tax_rate


# print(f"Default value: {compute_sales_tax(1000)}")
# print(f"Custom value: {compute_sales_tax(1000, 0.2)}")
# print(compute_sales_tax())


# def calculate_discount(price, base_discount=0.05, vip_discount=0.0, coupon_discount=0.0):
#     if vip_discount:
#         total_discount_rate = base_discount + vip_discount
#     else:
#         total_discount_rate = base_discount  + coupon_discount
#     return price * (1.0 - total_discount_rate)


# shopping_cart = [
#     {
#         "price": 140,
#         "vip_discount": 0.3
#     },
#     {
#         "price": 1300,
#         "coupon_discount": 0.4
#     }
# ]

# for purchase in shopping_cart:
#     vip = purchase.get("vip_discount")
#     coupon = purchase.get("coupon_discount")
#     if vip:
#         final_price = calculate_discount(purchase["price"], vip_discount=vip)
#     else:
#         final_price = calculate_discount(purchase["price"], coupon_discount=coupon)
#     print(final_price)

# def calculate_discount(price, discounts={}):
#     total_discount = discounts.get("vip", 0.0) + discounts.get("base", 0.05) + discounts.get("coupon", 0.0)
#     return price * (1.0 - total_discount)


# print(calculate_discount(1000, discounts={"vip": 0.2, "base": 0.1}))
# print(calculate_discount(1000))


# def sum_all_transactions(*sales, client_name):
#     print(f"Client: {client_name.title()}")
#     print(f"Recieved {len(sales)} transactions.")
#     total = sum(sales)
#     return total


# print(sum_all_transactions(10, 20, 30, 200, 30, 842, 234, client_name="Jack SMith"))

# print(sum_all_transactions(100, 200, 30, 40, 50, 38, 23))

# s = [100, 200, 30, 40, 50, 38, 23]

# print(sum_all_transactions(*s))


# def create_customer_record(customer_id, **attributes):
#     record = {"id": customer_id}
#     record.update(attributes)
#     return record


# print(create_customer_record(1, name="Jack", surname="Smith", vip_discount=True))


# def calculate_tax(price: int | float, tax_rate: float = 0.24) -> None:
#     print(price * tax_rate)


# calculate_tax(10, [1, 2, 3])


# def none_vs_bool(popular: bool):
#     if popular == True:
#         print('OK')
#     elif popular == False:
#         print("NOK")


# none_vs_bool(True)
# none_vs_bool(False)
# none_vs_bool(None)


# def calculate_average(metrics: list[int|float]) -> float:
#     if not metrics:
#         return 0.0
#     return sum(metrics) / len(metrics)

# m = [0.23, 12.43, 95, 32, 23.12]

# print(calculate_average([]))
# print(calculate_average(m))


# def get_total_category_spend(categories: dict[str, float]):
#     print(categories)


# a, b, c = 1, 2, 3
# function_calls = 1


# def local():
#     global function_calls, c
#     function_calls *= 2
#     a, b, c = 10, 20, 30
#     print("Local", a, b, c)

# local()
# print("Global", a, b, c)
# print(function_calls)


# people_string = ""

# for name in ["Jack", 'Bob', 'Sarah']:
#     people_string += name + " "

# print(people_string)



# def parse_currency(value_str: str, default: float = 0.0) -> float:

#     if not value_str and not isinstance(value_str, str):
#         return default

#     cleaned = value_str.strip()
#     if cleaned in {"N/A", "-", "null", ""}:
#         return default

#     is_negative = "-" in cleaned

#     for char in {"$", "€", "¥", "₹", " ", ",", "(", ")"}:
#         cleaned = cleaned.replace(char, "")


#     try:
#         val = float(cleaned)
#         return -val if is_negative else val
#     except ValueError:
#         return default

# print(parse_currency("$ 1,250.00"))
# print(parse_currency("¥ 1250.00"))
# print(parse_currency("  N/A"))
# print(parse_currency("($ 350 )"))


# import helpers as h

# h.say_hello()
# h.greet_person("Jack")

from helpers import PI, say_hello as sh

def say_hello():
    print("GREETINGS")

print(PI)

say_hello()
sh()
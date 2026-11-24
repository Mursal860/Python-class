# def exam_day():
#    print("Good luck, baby mursal")

# exam_day()

# def show_course():
#         print("Course: Python for Data Science")
#         print("Credits: 4")

# print("Before the call")
# show_course()
# print("After the call")

# def greet(name):
#      print(f"Hello , {name}")
     
# greet("Mursal")
# greet("Najma")

# def student_record(name, major, year):
#     print(F"The student name is {name} studing in {major} and she is in year {year}")
    
# student_record("Maya", "computer science", 3)

# def substruct(first, second):
#     print(f"The first number is {first}, and the second is {second}")
#     print(f"The difference is {first - second}")

# substruct(20,12)

# docstrings:

# def Celcius_to_Farhniet(Celcius):
#     """Converting Farhniet to celcius"""
#     return Celcius*9/5 + 32
# print(Celcius_to_Farhniet(30))
# print(Celcius_to_Farhniet.__doc__)

# def square(number):
#     return number ** 2

# result= square(6)

# print(result)
# print(square(9))

# def printed_square(number):
#     print(number **2)
    
# def returned_square(number):
#     return(number ** 2)

# first= printed_square(8)
# second= returned_square(9)

# print(first)
# print(second)

# def add_five(number):
#     result = number + 5
#     return result  # Sends the calculated value back

# # We store the returned value in a variable
# total = add_five(10)
# print(total)

# def check_age(age):
#     if age < 18:
#         return "Access Denied"  # Function ends here if age < 18
    
#     # This code only runs if the return above didn't trigger
#     return "Access Granted"

# print(check_age(15))  # Output: Access Denied
# print(check_age(20))

# def squared(base, exponent):
#     return(base ** exponent)

# print(squared(2,3))
# print(squared(3,2))


# def student_label(name, major, year):
#   return f"{name} | {major} | Year {year}"

# print(student_label("Amina", major="AMDS", year=2))

# def calculate_total(price, quantity=1, discount=0.05):
#  subtotal = price * quantity
#  return subtotal * (1 - discount)

# print(calculate_total(100))
# print(calculate_total(100, quantity=3))
# print(calculate_total(100, quantity=3, discount=0.10))

# def calculate_mean(*values):
#   if not values:
#    return None
#   return sum(values) / len(values)

# print(calculate_mean(10, 20, 30))
# print(calculate_mean(4, 6))
# print(calculate_mean())

# def build_profile(name, **details):
#  profile = {"name": name}
#  profile.update(details)
#  return profile

# student = build_profile(
#  "Maya",
#  major="AMDS",
#   year=2,
#  country="Nepal"
# )

# print(student)

# def describe(name, major, year):
#    return f"{name}, {major}, Year {year}"

# positional = ["Amina", "AMDS", 2]
# keywords = {"name": "Disha", "major": "Economics", "year": 3}

# print(describe(*positional))
# print(describe(**keywords))

# def calculate_area(L, W):
#     area= L*W
#     print("area is ",area)
    
# calculate_area(30,10)

# try:
#     print(area)
# except NameError as error:
#     print(type(error).__name__)

# TAX_RATE = 0.15

# def price_with_tax(price):
#    return price * (1 + TAX_RATE)

# print(price_with_tax(200))

# a local variable can dominate or shadow a global variable

# value=10

# def show_value():
#     value=25
#     print("inside", value)
    
# show_value()
# print("outside", value)

# count = 0

# def register_call():
#    global count
#    count += 1

# register_call()
# register_call()
# register_call()

# print(count)

# def with_bonus(scores):
#     return[ score +5 for score in scores]
    
        
# marks=[70,75,80]
# adjusted=with_bonus(marks)

# print(marks)
# print(adjusted)

# def safe_mean(values: list[float]):
#     if not values:
#         return None
#     return sum(values)/len(values)
    
# print(safe_mean([10.0, 14.0]))
# print(safe_mean([]))

# Student_Record={
#            "Name": "Mursal", "Major": "Computer Science", "Year": 3
# }

# for key,value in Student_Record.items():
#     print(f"{key}:{value}")

# Names=["Mursal", "Katayon", "Zahra", "Shahr Bano"]
# Scores=[100, 98, 90, 95]

# for name,score in zip(Names,Scores):
#     print(f"{name}, {score}")

# for row in range(1,3):
#     for column in range(1,3):
#         print(f"({row},{column})",end="")
        
#     print()
# import copy
# original=[[1,2,3,], [4,5,6]]
# deep=copy.deepcopy(original)
# deep[0][0] =15
# print(deep)
# print(original)

# letters = ["A", "B", "C", "D", "E"]

# print(letters[::-1])
# print(letters[4:1:-1])

# Dictionaries


# def midterm_prepration(name):
#     print(f"Yeyy go on {name}")
    
# midterm_prepration("Mursal")

# def square(number):
#     return number**2
# def square_print(number):
#     print (number**2)

# first=square(7)
# second=square_print(7)

# print(first)
# print(second)

# def student_record(name, major, year):
#     return(f" name {name}| major:{major} | year{year}")

# print(student_record(major="Computer science", name="Mursal", year=3))

# def calculate_area(length, width):
#    area = length * width
#    print(area)

# calculate_area(5, 3)

# try:
#  print(area)
# except NameError as error:
#  print(type(error).__name__)

# data = [7, -2, 0, 9, -5, 4]
# clean = []

# for value in data:
#   if value < 0:
#    continue
#   clean.append(value)
  
# print(clean)

# records={
#    "Mursal": 100,
#    "Maryam": 85,
#    "Sara": 65
# }
# items_view=records.items()
# print(list(items_view))

scores = {"Amina": 82, "Disha": 91, "Maya": [9.5, 10, 2]}

final=scores.copy()
final ["Maya"][2]=6

print(scores)
print(final)
print(scores["Maya"] is final["Maya"])
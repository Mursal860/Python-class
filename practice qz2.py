# practice for quiz 2 python
# mybag = [12, 9, 3, 5, 6]
# print(mybag[-3:])

# my_list=[1, 2, 5, 6, 7]
# my_list.insert(1,18)
# print(my_list)
# my_list.sort()
# print(my_list)

# my_list=[1, 2, 5, 6, 7]
# my_list.insert(1, 7)
# print(my_list)
# # my_list.remove(7)
# my_list.pop(3)
# print(my_list)
# print(len(my_list))
# print(min(my_list))
# print(max(my_list))

# mycourses = ['Database', 'Python and R', 'cloud computing', 'Blockchain']
# print(mycourses.index ('Blockchain'))
# for item in mycourses:
#     print(item.upper())

# from copy import deepcopy
# even_numbers=[2, 4, 6, 8]
# copylist=even_numbers.copy()
# print(copylist)

# shallow copy and deepcopy
# import copy
# original=[[1, 3], [ 5, 7, 9]]
# shallow=copy.copy(original)
# shallow[0][0]=11
# print(shallow)
# print(original)

# deepcopy= copy.deepcopy(original)
# deepcopy[0][1]=13
# print(deepcopy)
# print(original)


# letters=list("Mursal")
# numbers_list=list(range(1,5))
# print(letters)
# print(numbers_list)

furniture=['chair', 'table', 'Mirror', 'sofa']
# print(f"The {furniture[-1]} is next to {furniture[-3]}")
# a = [1, 2]
# b = [1, 2]
# for position, item in enumerate(furniture, start=1):
#   print(f"{position}.{item}")

# a.append([3, 4])
# b.extend([3, 4])
# print(a)
# print(b)
# print(len(a), len(b))

# numbers = [3, 8, 11, 14, 5, 20]
# total = 0
# count = 0

# for number in numbers:
#    if number % 2 == 0:
#      total += number
#      count += 1
# print(total)
# print(count)

# data = [7, -2, 0, 9, -5, 4]
# clean = []
# for value in data:
#       if value < 0:
#          continue
#       clean.append(value)
# print(clean)
# print(sum(clean))

# original = [10, 20, 30]
# copy_a = original[:]
# copy_b = original.copy()
# copy_c = list(original)

# copy_a[0] = 99

# print(original)
# print(copy_a)
# print(original is copy_a)

# items=["pen","notebook","sharpender", "mirror", "cattle"]
# prices=[10, 60, 15, 30, 680]

# for item,price in zip(items, prices):
#     print(f" Each {item} costs tk{price}.")

# values = [10, 20, 30, 40, 50]
# first, *middle, last = values
# print(first)
# print(*middle)
# print(last)

# furniture = ["table", "chair", "rack", "shelf", "bed"]

# del furniture[2]
# del furniture[-2:]

# furniture.remove("lump")

# animals = ["cat", "bat", "rat", "elephant"]

# last = animals.pop()
# first = animals.pop(0)

# print(last)
# print(first)
# print(animals)

# numbers = [1, 2, 3, 4, 5]
# squared= [number ** 2 for number in numbers]
# print(squared)

# new_list=[3, 1, 3, 2, 1, 4]
# unique=[]
# for item in new_list:
#         if item not in unique:
#             unique.append(item)

# print(unique)

# list = [-3, 4, 0, 7, -1, 8]
# square=[]
# for item in list:
#     if item > 0:
#         square.append(item)

# squared= [item ** 2 for item in square]

# print(square)
# print(squared)

#Dictionary

# Student =dict (  Name = "Mursal", Major = "Computer science", CGPA =4.0,Id  =222280, Active = True )



# print(Student)
# print(type(Student))
# print(len(Student))

# fields=["name", "Id", "Major"]
# Values=["Maya", "221290", "Computer science"]
# recordes=dict(zip(fields, Values))
# print(recordes)

# Regestration ={
#     "Name": "Maya",
#     "Id"  : "12",
#     "Service" : "Taking shower",
#     "Background" : "Nepal",
#     "Character"  : "Confident",
#     ("confident", "Tall") : "Maya"
# }

# print(Regestration["Service"])
# print(len(Regestration))
# print(Regestration["Id"])
# print(Regestration[("confident", "Tall")])
#

# try:

#   list = {
#     [1,2] : "Mursal"
# }

# except TypeError as error:
#     print(type(error).__name__)
#     print(error)

# Records={ "Name" :"Mursal", "ID": "222280", "CGPA": 4.0 

# }

# # print(Records.get("Name"))
# # print(Records.get("Last Name", "Not provided"))
# # print(Records.get("Favorite Subject", "Not given"))
# # Records["Name"] = "Sharifa"

# Records.update ({ 
#                      "CGPA" : 4.11,
#                     "Minor" : "Data Science" ,
#                     "Mentality" : "Strong",
#                     "Goal" :"Achievable"
                   

# })
# print(Records)

# Records={
#        "Name": "Mursal",
#        "L_name" : "Salar",
#        "Id" : 222280
# }
# del Records["L_name"]
# print(Records)

#iterating over dictionaries

# Records={
#        "Name": "Mursal",
#        "L_name" : "Salar",
#        "Id" : 222280
# }
# print(Records.keys())

# for Record in Records.values():
#     print(Record)

# for fields,values in Records.items():
#     print(f"{fields} is {values}")

# scores = {"Amina": 82, "Disha": 91, "Maya": 46, "Nora": 73}

# for name,scores in scores.items():
#     if scores > 80:
#         print("Class! your first position is :", name)

# print(scores.keys())
# print(scores.values())
# print(scores.items())

# Scores= {"Maryam": 75, "Fatima": 90, "Shirin": 95}

# First_position= max(Scores, key=Scores.get)
# Failed_one = min(Scores, key=Scores.get)

# print(First_position, Scores[First_position])
# print(Failed_one, Scores[Failed_one])

#shallow copy in dictionaries
# Original={ 
#         "Name": "Mursal",
#         "L_name" : "Salar",
#          "Id" : 222280
# }

# Fake= Original.copy()

# Fake["Id"] = 212280

# print(Original)
# print(Fake)
# print(Original is Fake)

# original = {
#    "name": "Amina",
#    "scores": [78, 82, 91]
#    }
# Fake = original.copy()
# Fake["scores"][0] = 12
# print(original)
# print(Fake)
# print(original["scores"] is Fake["scores"])

# dictionary comprehension
# Squares={  
#              number: number ** 2 for number in range(1,6)
# }

# print(Squares)
inventory = {"pen": 12, "book": 5}

print(inventory.get("pen", 0))
print(inventory.get("ruler", 0))

inventory["ruler"] = inventory.get("ruler", 0) + 3
print(inventory)
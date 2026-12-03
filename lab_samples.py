# Python for Data Science - Sample Lab Final Questions
# Solutions written in a simple style similar to the provided Lab dictionari.py examples.

import numpy as np
import pandas as pd


# 1st question: Conditional Statements - Student Grade

mark = int(input("Enter the mark: "))

if mark < 0 or mark > 100:
    print("Invalid mark")
else:
    if mark >= 80:
        grade = "A"
    elif mark >= 70:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    elif mark >= 50:
        grade = "D"
    else:
        grade = "F"

    if mark >= 50:
        result = "Pass"
    else:
        result = "Fail"

    print("Grade:", grade)
    print("Result:", result)


# 2nd question: Control Flow - Number Analysis

n = int(input("\nEnter a positive integer: "))

if n <= 0:
    print("Invalid input")
else:
    even_sum = 0
    odd_count = 0
    divisible_sum = 0

    for num in range(1, n + 1):
        if num % 2 == 0:
            even_sum += num
        else:
            odd_count += 1

        if num % 3 == 0 and num % 5 == 0:
            divisible_sum += num

    average = sum(range(1, n + 1)) / n

    print("Sum of even numbers:", even_sum)
    print("Number of odd numbers:", odd_count)
    print("Sum of numbers divisible by both 3 and 5:", divisible_sum)
    print("Average:", average)


# 3rd question: Lists and Control Flow

numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]

non_negative = []
unique_numbers = []

even_sum = 0
negative_count = 0

for num in numbers:
    if num < 0:
        negative_count += 1
        continue

    non_negative.append(num)

    if num not in unique_numbers:
        unique_numbers.append(num)

    if num % 2 == 0:
        even_sum += num

selected_numbers = numbers[1:8:2]

print("\nNon-negative numbers:", non_negative)
print("Unique non-negative numbers:", unique_numbers)
print("Sum of even non-negative numbers:", even_sum)
print("Number of negative numbers:", negative_count)
print("Elements at indices 1, 3, 5 and 7:", selected_numbers)


# 4th question: Dictionary-Based Grocery Bill

products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
}

ordered_products = {}

print("\nAvailable Products:")
for item, price in products.items():
    print(item, ": Tk", price)

while True:
    product = input("\nEnter product name (or done): ").lower()

    if product == "done":
        break

    if product not in products:
        print("Product not available")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity")
        continue

    ordered_products[product] = ordered_products.get(product, 0) + quantity

print("\nItemised Bill:")
grand_total = 0

for product, quantity in ordered_products.items():
    unit_price = products[product]
    item_total = unit_price * quantity

    print("Product:", product)
    print("Unit price: Tk", unit_price)
    print("Quantity:", quantity)
    print("Item total: Tk", item_total)

    grand_total += item_total

print("Grand total: Tk", grand_total)


# 5th question: Function, List and Conditional Statements

def analyse_marks(marks):
    highest = max(marks)
    lowest = min(marks)
    average = sum(marks) / len(marks)

    passed = 0
    failed = 0

    for mark in marks:
        if mark >= 50:
            passed += 1
        else:
            failed += 1

    return highest, lowest, average, passed, failed


student_marks = [78, 45, 82, 39, 67, 50, 91]

highest, lowest, average, passed, failed = analyse_marks(student_marks)

print("\nHighest mark:", highest)
print("Lowest mark:", lowest)
print("Average mark:", average)
print("Number of students passed:", passed)
print("Number of students failed:", failed)


# 6th question: Functions with *args

def student_result(name, *marks):
    if len(marks) == 0:
        print("No marks provided")
        return {
            "name": name,
            "total": 0,
            "average": 0,
            "status": "No marks provided"
        }

    total = sum(marks)
    average = total / len(marks)

    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    result = {
        "name": name,
        "total": total,
        "average": average,
        "status": status
    }

    return result


result_1 = student_result("Amina", 70, 80, 75)
result_2 = student_result("Maya", 45, 38, 51, 42)
result_3 = student_result("Nora")

print("\nStudent 1:", result_1)
print("Student 2:", result_2)
print("Student 3:", result_3)


# 7th question: Basic NumPy Array Operations

marks = np.array(
    [72, 85, 49, 90, 67, 55, 38, 76, 81, 60, 45, 88]
)

print("\nNumber of dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Data type:", marks.dtype)

print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))
print("Standard deviation:", np.std(marks))

passed_marks = marks[marks >= 60]
print("Marks greater than or equal to 60:", passed_marks)

below_50 = np.sum(marks < 50)
print("Number of marks below 50:", below_50)

matrix = marks.reshape(3, 4)
print("3 x 4 Matrix:")
print(matrix)

row_sum = np.sum(matrix, axis=1)
print("Sum of each row:", row_sum)


# 8th question: NumPy Sales Analysis

sales = np.array([
    [120, 150, 135, 170],
    [80, 95, 110, 105],
    [200, 180, 220, 240]
])

product_sales = np.sum(sales, axis=1)
month_sales = np.sum(sales, axis=0)

print("\nTotal sales of each product:", product_sales)
print("Total sales of each month:", month_sales)

highest_product = np.argmax(product_sales)
print("Product with highest total sales: Product", highest_product + 1)

lowest_month = np.argmin(month_sales)
print("Month with lowest total sales: Month", lowest_month + 1)

modified_sales = sales.copy()
modified_sales[modified_sales < 100] = 0

print("Original sales array:")
print(sales)

print("Modified sales array:")
print(modified_sales)


# 9th question: Pandas DataFrame and Excel Export

data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Quiz": [18, 12, 16, 9, 15],
    "Midterm": [25, 19, 28, 15, 22],
    "Final": [45, 31, 40, 25, 38]
}

df = pd.DataFrame(data)

print("\nOriginal DataFrame:")
print(df)

df["Total"] = df["Quiz"] + df["Midterm"] + df["Final"]
df["Average"] = df["Total"] / 3
df["Status"] = ["Pass" if total >= 50 else "Fail" for total in df["Total"]]

print("\nCompleted DataFrame:")
print(df)

passed_students = df[df["Status"] == "Pass"]
print("\nStudents who passed:")
print(passed_students)

df = df.sort_values(by="Total", ascending=False)

print("\nDataFrame sorted by Total:")
print(df)

df.to_excel("student_results.xlsx", index=False)
print("Data exported successfully")


# 10th question: Importing Excel and Handling Missing Values

df = pd.read_excel("employee_data.xlsx")

print("\nFirst five rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

df["Department"] = df["Department"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["Experience"] = df["Experience"].fillna(df["Experience"].mean())

df["Salary_Level"] = np.where(
    df["Salary"] >= 60000,
    "High",
    np.where(df["Salary"] >= 40000, "Medium", "Low")
)

df = df.drop_duplicates()

print("\nCleaned DataFrame:")
print(df)

df.to_excel("cleaned_employee_data.xlsx", index=False)
print("Cleaned data exported successfully")


import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Students\Downloads\industry.csv")
print(df)

a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(a)


# 1st question: Create, Update and Remove Dictionary Data

student = {"name": "Amina", "age": 20, "score": 78}

student["score"] = 85
student["major"] = "AMDS"

removed_age = student.pop("age")

print("Updated student:", student)
print("Removed age:", removed_age)


# 2nd question: Safe Product-Price Lookup

prices = {"pen": 15, "book": 120, "bag": 850}
requested_items = ["book", "ruler", "pen"]

for item in requested_items:
    price = prices.get(item)

    if price is not None:
        print(f"{item}: Tk {price}")
    else:
        print(f"{item}: not found")


# 3rd question: Find Low-Stock Products

stock = {"pen": 12, "book": 3, "bag": 2,
         "ruler": 9, "calculator": 1}

total_units = sum(stock.values())

low_stock = {item: qty for item, qty in stock.items() if qty < 5}

print("Total units:", total_units)
print("Low stock:", low_stock)


# 4th question: Build a Word-Frequency Dictionary

words = ["model", "data", "python", "data",
         "model", "analysis", "data"]

repetition = {}

for word in words:
    repetition[word] = repetition.get(word, 0) + 1

repeated_words = [word for word, count in repetition.items() if count > 1]

print("Frequency:", repetition)
print("Repeated words:", repeated_words)


# 5th question: Merge Two Delivery Dictionaries

delivery_1 = {"pen": 12, "book": 5, "bag": 2}
delivery_2 = {"book": 4, "ruler": 10, "pen": 3}

combined = delivery_1.copy()

for item, quantity in delivery_2.items():
    combined[item] = combined.get(item, 0) + quantity

grand_total = sum(combined.values())

print("Combined delivery:", combined)
print("Grand total:", grand_total)


# 6th question: Grade Distribution from a List

marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]

valid_marks = [mark for mark in marks if 0 <= mark <= 100]

grade_counts = {"A": 0, "B": 0, "C": 0, "F": 0}

for mark in valid_marks:

    if mark >= 80:
        grade_counts["A"] += 1

    elif mark >= 70:
        grade_counts["B"] += 1

    elif mark >= 60:
        grade_counts["C"] += 1

    else:
        grade_counts["F"] += 1

average = sum(valid_marks) / len(valid_marks)

print("Valid marks:", valid_marks)
print("Grade counts:", grade_counts)
print(f"Average: {average:.2f}")


# 7th question: Group Students by Major

students = [
    {"name": "Amina", "major": "AMDS"},
    {"name": "Maya", "major": "Economics"},
    {"name": "Disha", "major": "AMDS"},
    {"name": "Nora", "major": "Public Health"},
    {"name": "Lina", "major": "Economics"}
]

groups = {}

for student in students:
    major = student["major"]
    name = student["name"]

    if major not in groups:
        groups[major] = []

    groups[major].append(name)

counts = {major: len(names) for major, names in groups.items()}

print("Groups:", groups)
print("Counts:", counts)


# 8th question: Analyse a Nested Results Dictionary

scores = {
    "Amina": {"python": 82, "statistics": 76, "calculus": 88},
    "Maya": {"python": 58, "statistics": 64, "calculus": 61},
    "Disha": {"python": 91, "statistics": 89, "calculus": 94},
    "Nora": {"python": 45, "statistics": 52, "calculus": 56}
}

results = {}

for student, subjects in scores.items():

    average = sum(subjects.values()) / len(subjects)

    if average >= 60:
        status = "Pass"
    else:
        status = "Fail"

    results[student] = {
        "average": round(average, 2),
        "status": status
    }

highest_student = max(results, key=lambda name: results[name]["average"])

print("Results:", results)
print("Student with highest average:", highest_student)
print("Highest average:", results[highest_student]["average"])


# 9th question: Process Inventory Transactions

stock = {"pen": 10, "book": 5, "bag": 2}

transactions = [
    {"type": "receive", "item": "pen", "quantity": 4},
    {"type": "sell", "item": "book", "quantity": 3},
    {"type": "sell", "item": "bag", "quantity": 5},
    {"type": "receive", "item": "ruler", "quantity": 6},
    {"type": "sell", "item": "pen", "quantity": 8}
]

accepted = 0
rejected = 0

for transaction in transactions:

    item = transaction["item"]
    quantity = transaction["quantity"]
    action = transaction["type"]

    if action == "receive":

        stock[item] = stock.get(item, 0) + quantity
        accepted += 1

    elif action == "sell":

        if stock.get(item, 0) >= quantity:

            stock[item] -= quantity
            accepted += 1

        else:

            print(f"Rejected: Not enough {item} in stock")
            rejected += 1

print("Final stock:", stock)
print("Accepted transactions:", accepted)
print("Rejected transactions:", rejected)


# 10th question: Mini-Project: Product Revenue Analysis

sales = [
    {"product": "Pen", "quantity": 3, "price": 15},
    {"product": "Book", "quantity": 2, "price": 120},
    {"product": "Pen", "quantity": 5, "price": 15},
    {"product": "Bag", "quantity": 1, "price": 850},
    {"product": "Book", "quantity": -1, "price": 120},
    {"product": "Ruler", "quantity": 4, "price": 20}
]

revenue_by_product = {}
total_revenue = 0
high_revenue_transactions = []
invalid_records = 0

for sale in sales:

    product = sale["product"]
    quantity = sale["quantity"]
    price = sale["price"]

    if quantity <= 0 or price < 0:

        invalid_records += 1
        continue

    revenue = quantity * price

    revenue_by_product[product] = revenue_by_product.get(product, 0) + revenue

    total_revenue += revenue

    if revenue >= 200:
        high_revenue_transactions.append(sale)

highest_product = max(revenue_by_product, key=revenue_by_product.get)

print("Revenue by product:", revenue_by_product)
print("Total revenue: Tk", total_revenue)
print("Product with highest revenue:", highest_product)
print("Highest product revenue: Tk", revenue_by_product[highest_product])
print("Transactions with revenue at least Tk 200:", high_revenue_transactions)
print("Invalid records:", invalid_records)





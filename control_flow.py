



# 1st question: Classify the Values in a List

values = [12, -5, 0, 7, -3, 0, 18, -1]

positive_values = []
negative_values = []
zero_values = []

for value in values:

    if value > 0:
        positive_values.append(value)

    elif value < 0:
        negative_values.append(value)

    else:
        zero_values.append(value)

print("Positive:", positive_values)
print("Negative:", negative_values)
print("Zero:", zero_values)

print("Counts:",
      len(positive_values),
      len(negative_values),
      len(zero_values))


# 2nd question: Clean and Summarise Sensor Readings

readings = [21.5, None, 24.0, 31.2, -4.0, 28.5, None, 35.1]

clean_readings = []

for reading in readings:

    if reading is None:
        continue

    if reading < 0 or reading > 50:
        continue

    clean_readings.append(reading)

average = sum(clean_readings) / len(clean_readings)

alerts = []

for reading in clean_readings:

    if reading > 30:
        alerts.append(reading)

print("Clean readings:", clean_readings)
print(f"Average: {average:.2f}")
print("Alerts:", alerts)


# 3rd question: Student Marks and Grade Distribution

marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]

valid_marks = []

for mark in marks:

    if 0 <= mark <= 100:
        valid_marks.append(mark)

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

highest = max(valid_marks)
lowest = min(valid_marks)

print("Valid marks:", valid_marks)

print("Grade counts:",
      "A =", grade_counts["A"],
      "B =", grade_counts["B"],
      "C =", grade_counts["C"],
      "F =", grade_counts["F"])

print(f"Average: {average:.2f}")
print("Highest:", highest)
print("Lowest:", lowest)


# 4th question: Find All Positions of a Target

numbers = [4, 7, 2, 7, 9, 7, 1]
target = 7

positions = []

for index in range(len(numbers)):

    if numbers[index] == target:
        positions.append(index)

# Find the first occurrence using break

first_occurrence = -1

for index in range(len(numbers)):

    if numbers[index] == target:
        first_occurrence = index
        break

print("Target:", target)
print("Positions:", positions)
print("Number of occurrences:", len(positions))

if first_occurrence != -1:
    print("First occurrence:", first_occurrence)
else:
    print("First occurrence: Target not found")


# 5th question: Remove Duplicates while Preserving Order

items = ["pen", "book", "pen", "bag", "book", "ruler", "pen"]

unique_items = []
repeated_occurrences = []

for item in items:

    if item not in unique_items:
        unique_items.append(item)

    else:
        repeated_occurrences.append(item)

print("Unique items:", unique_items)
print("Repeated occurrences:", repeated_occurrences)


# 6th question: Find the Second-Largest Distinct Value

numbers = [14, 8, 21, 21, 5, 17, 14]

largest = None
second_largest = None

for number in numbers:

    if largest is None or number > largest:

        if number != largest:
            second_largest = largest

        largest = number

    elif number != largest:

        if second_largest is None or number > second_largest:
            second_largest = number

if second_largest is not None:

    print("Largest distinct value:", largest)
    print("Second-largest distinct value:", second_largest)

else:
    print("There are fewer than two distinct values.")


# 7th question: Menu-Driven List Manager

my_list = []

while True:

    print("\n========== LIST MENU ==========")
    print("1. Add an item")
    print("2. Remove an item")
    print("3. Display the list")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":

        item = input("Enter item to add: ")
        my_list.append(item)

        print(item, "added successfully.")

    elif choice == "2":

        item = input("Enter item to remove: ")

        if item in my_list:
            my_list.remove(item)
            print(item, "removed successfully.")

        else:
            print("Item not found in the list.")

    elif choice == "3":

        print("Current list:", my_list)

    elif choice == "4":

        print("Exiting the program. Goodbye!")
        break

    else:

        print("Invalid choice.")


# 8th question: Shopping Basket with Parallel Lists

items = ["Notebook", "Pen", "Calculator", "Folder"]

prices = [120.0, 15.0, 850.0, 80.0]

quantities = [2, 5, 1, 3]

subtotal = 0

print("\n========== SHOPPING BASKET ==========")

for i in range(len(items)):

    total = prices[i] * quantities[i]

    subtotal += total

    print(f"{items[i]}: Tk {total:.2f}")

# Calculate discount

if subtotal >= 1000:
    discount = subtotal * 0.10

elif subtotal >= 500:
    discount = subtotal * 0.05

else:
    discount = 0

# Calculate amount after discount

amount_after_discount = subtotal - discount

# Calculate delivery charge

if amount_after_discount >= 1000:
    delivery = 0

else:
    delivery = 60

final_total = amount_after_discount + delivery

print("-------------------------------------")
print(f"Subtotal: Tk {subtotal:.2f}")
print(f"Discount: Tk {discount:.2f}")
print(f"Delivery charge: Tk {delivery:.2f}")
print(f"Final total: Tk {final_total:.2f}")


# 9th question: Analyse a Nested List of Scores

scores = [
    [78, 82, 91],
    [65, 70, 68],
    [90, 88, 94],
    [55, 61, 58]
]

averages = []
passing_students = 0

for i in range(len(scores)):

    total = 0

    for j in range(len(scores[i])):
        total += scores[i][j]

    average = total / len(scores[i])

    averages.append(average)

    print(f"Student {i}: Total = {total}, Average = {average:.2f}")

    if average >= 60:
        passing_students += 1

highest_average = max(averages)

highest_student = averages.index(highest_average)

print("Averages:", averages)
print("Passing students:", passing_students)
print("Student with highest average: Student", highest_student)


# 10th question: Mini-Project: Weekly Temperature Analysis

temperatures = [
    29.5, 31.0, None, 33.5, 34.0, 32.0, 35.5,
    36.0, None, 30.5, 28.0, 37.0, 38.0, 34.5
]

# 1. Create a clean list

clean_temperatures = []

missing_indices = []

for i in range(len(temperatures)):

    if temperatures[i] is None:
        missing_indices.append(i)
        continue

    clean_temperatures.append(temperatures[i])


# 2. Calculate mean, minimum and maximum

mean_temp = sum(clean_temperatures) / len(clean_temperatures)

minimum_temp = min(clean_temperatures)

maximum_temp = max(clean_temperatures)


# 3. Find temperatures above the mean

above_mean = []

for temp in clean_temperatures:

    if temp > mean_temp:
        above_mean.append(temp)


# 4. Count hot days (temperature >= 35)

hot_days = 0

for temp in clean_temperatures:

    if temp >= 35:
        hot_days += 1


# 5. Find the longest consecutive run of hot days

current_run = 0
longest_run = 0

for temp in temperatures:

    if temp is not None and temp >= 35:

        current_run += 1

        if current_run > longest_run:
            longest_run = current_run

    else:
        current_run = 0


# 6. Display missing reading indices

print("\n========== TEMPERATURE ANALYSIS ==========")

print("Clean temperatures:", clean_temperatures)

print(f"Mean temperature: {mean_temp:.2f} C")

print(f"Minimum temperature: {minimum_temp:.2f} C")

print(f"Maximum temperature: {maximum_temp:.2f} C")

print("Temperatures above mean:", above_mean)

print("Number of hot days:", hot_days)

print("Longest consecutive hot days:", longest_run)

print("Missing reading indices:", missing_indices)

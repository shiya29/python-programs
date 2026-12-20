# day 2 loops

# Example 1: For Loop and While Loop

print("For Loop Example:")

for i in range(1, 6):
    print("Number:", i)

print("\nWhile Loop Example:")

count = 1

while count <= 5:
    print("Count:", count)
    count += 1

print("Loop Execution Completed")


# example 2: For Loop: Display Student Marks

student_marks = [85, 90, 78, 88, 95]

print("Student Marks:")

for mark in student_marks:
    print("Mark:", mark)

total = 0

for mark in student_marks:
    total += mark

average = total / len(student_marks)

print("Total Marks:", total)
print("Average Marks:", average)

# example 3: While Loop: Calculate Sum of Numbers

number = 1
total = 0

while number <= 10:
    total += number
    print("Current Number:", number)
    number += 1

print("Sum of Numbers:", total)
print("Calculation Completed")

# example 4
# Nested Loop: Multiplication Tables

for number in range(1, 4):
    print("\nMultiplication Table:", number)

    for i in range(1, 6):
        result = number * i
        print(number, "x", i, "=", result)

print("\nAll Tables Completed")

#example 5
# Break and Continue Statements

print("Break Statement:")

for number in range(1, 8):
    if number == 5:
        break
    print(number)

print("\nContinue Statement:")

for number in range(1, 8):
    if number == 4:
        continue
    print(number)

print("\nLoop Execution Completed")
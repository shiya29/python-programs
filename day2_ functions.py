# day2 functions 

#example 1
#  Creating and Calling a Function

def student_details():
    name = "Anu"
    age = 21
    department = "CSE"
    college = "Engineering College"

    print("Student Details")
    print("Name:", name)
    print("Age:", age)
    print("Department:", department)
    print("College:", college)

student_details()

print("Function Executed Successfully")

# example 2
# Function with Parameters

def calculate_total(num1, num2):
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2

    print("First Number:", num1)
    print("Second Number:", num2)
    print("Addition:", addition)
    print("Subtraction:", subtraction)
    print("Multiplication:", multiplication)

calculate_total(25, 15)

# example 3
# Function with Return Value

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

student_marks = [85, 90, 78, 88, 95]

total, average = calculate_average(student_marks)

print("Student Marks:", student_marks)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
else:
    print("Grade: C")

    # example 4
# Recursive Function

def factorial(number):
    if number == 0 or number == 1:
        return 1
    else:
        return number * factorial(number - 1)

num = 5

result = factorial(num)

print("Given Number:", num)
print("Factorial:", result)

print("Factorial Calculation Completed")
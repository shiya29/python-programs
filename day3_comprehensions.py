# day3 comprehensions

   example 1
# List Comprehension

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = [number ** 2 for number in numbers]

print("Original Numbers:", numbers)
print("Square of Numbers:", squares)

even_numbers = [number for number in numbers if number % 2 == 0]

print("Even Numbers:", even_numbers)

odd_numbers = [number for number in numbers if number % 2 != 0]

print("Odd Numbers:", odd_numbers)

example 2
# Dictionary Comprehension

students = ["Anu", "Priya", "Ravi", "Meena", "Arun"]

marks = [85, 90, 78, 95, 88]

student_details = {
    students[i]: marks[i]
    for i in range(len(students))
}

print("Student Mark Details:")

for name, mark in student_details.items():
    print(name, ":", mark)

print("Total Students:", len(student_details))
print("Highest Mark:", max(student_details.values()))
print("Lowest Mark:", min(student_details.values()))

example 3
# Set Comprehension

numbers = [1, 2, 2, 3, 4, 4, 5, 6]

square_numbers = {number ** 2 for number in numbers}

even_squares = {
    number ** 2
    for number in numbers
    if number % 2 == 0
}

print("Original Numbers:", numbers)
print("Unique Square Numbers:", square_numbers)
print("Even Square Numbers:", even_squares)
print("Total Unique Squares:", len(square_numbers))

example 4
# Nested List Comprehension

multiplication_table = [
    [number * i for i in range(1, 6)]
    for number in range(1, 6)
]

print("Multiplication Table:")

for row in multiplication_table:
    print(row)

print("First Row:", multiplication_table[0])
print("Second Row:", multiplication_table[1])
print("Fifth Row:", multiplication_table[4])
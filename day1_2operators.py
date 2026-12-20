#operators

# examplen1: Arithmetic Operators

a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Exponent:", a ** b)

#example:2 Comparison Operators

student1_marks = 85
student2_marks = 75

print("Student 1 is greater:", student1_marks > student2_marks)
print("Student 2 is greater:", student1_marks < student2_marks)
print("Both are equal:", student1_marks == student2_marks)
print("Marks are different:", student1_marks != student2_marks)
print("Student 1 has 85 or more:", student1_marks >= 85)
print("Student 2 has less than 80:", student2_marks <= 80)

#example:3 Logical Operators

age = 21
has_id = True
has_ticket = False

print("Eligible by age:", age >= 18)
print("Entry allowed:", age >= 18 and has_id)
print("Can enter:", has_ticket or has_id)
print("Age is below 18:", not (age >= 18))

if age >= 18 and has_id:
    print("You are eligible for entry")
else:
    print("Entry is not allowed")
#example :4 Assignment Operators

total = 100
print("Initial Total:", total)

total += 50
print("After Addition:", total)

total -= 20
print("After Subtraction:", total)

total *= 2
print("After Multiplication:", total)

total /= 2
print("After Division:", total)

total %= 60
print("After Modulus:", total)
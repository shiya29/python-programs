# day 2 conditional statements

#  Example: Conditional Statements

student_name = "Anu"
mark = 85

print("Student Name:", student_name)
print("Student Mark:", mark)

if mark >= 90:
    print("Grade: A")
elif mark >= 80:
    print("Grade: B")
elif mark >= 70:
    print("Grade: C")
elif mark >= 50:
    print("Grade: D")
else:
    print("Result: Fail")


#example 2: If Statement

name = "Priya"
age = 21

print("Name:", name)
print("Age:", age)

if age >= 18:
    print("You are eligible to vote.")
    print("Please carry your voter ID.")
    
print("Program completed.")

#example 3: If Statement

name = "Priya"
age = 21

print("Name:", name)
print("Age:", age)

if age >= 18:
    print("You are eligible to vote.")
    print("Please carry your voter ID.")
    
print("Program completed.")

#example 4: If-Elif-Else Statement

units = 250

print("Electricity Units:", units)

if units <= 100:
    print("Category: Low Usage")
    print("Bill Amount: Rs. 0")
elif units <= 200:
    print("Category: Medium Usage")
    print("Bill Amount: Rs. 500")
elif units <= 300:
    print("Category: High Usage")
    print("Bill Amount: Rs. 1000")
else:
    print("Category: Very High Usage")
    print("Bill Amount: Rs. 1500")

#example 5: Nested If Statement

student_name = "Arun"
age = 19
mark = 85

print("Student Name:", student_name)
print("Age:", age)
print("Mark:", mark)

if age >= 18:
    if mark >= 50:
        print("Admission Status: Eligible")
        print("Congratulations! Admission Approved.")
    else:
        print("Admission Status: Not Eligible")
else:
    print("Age Requirement Not Satisfied.")
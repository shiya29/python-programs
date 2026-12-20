# day_2 tuples and sets

# Common Example: Tuple and Set

student = ("Anu", 21, "CSE", 85)
subjects = {"Python", "Java", "SQL", "HTML"}

print("Student Details:", student)
print("Student Name:", student[0])
print("Student Age:", student[1])
print("Student Department:", student[2])

print("Subjects:", subjects)
print("Number of Subjects:", len(subjects))
print("Python Available:", "Python" in subjects)

# example 2 :bCreating and Accessing a Tuple

employee = ("Arun", 101, "Developer", 25000)

print("Employee Details:", employee)
print("Employee Name:", employee[0])
print("Employee ID:", employee[1])
print("Job Role:", employee[2])
print("Salary:", employee[3])
print("Total Elements:", len(employee))
print("Last Element:", employee[-1])

# example 3: Tuple Packing and Unpacking

student = ("Priya", 22, "Computer Science", 90)

name, age, department, mark = student

print("Student Information")
print("Name:", name)
print("Age:", age)
print("Department:", department)
print("Mark:", mark)

if mark >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")

# sets

#example 4:  Adding and Removing Elements in a Set

courses = {"Python", "Java", "HTML"}

print("Original Courses:", courses)

courses.add("SQL")
print("After Adding:", courses)

courses.update(["C", "JavaScript"])
print("After Updating:", courses)

courses.remove("HTML")
print("After Removing HTML:", courses)

courses.discard("PHP")
print("Final Courses:", courses)
print("Total Courses:", len(courses))

#example 5:  Set Operations

python_students = {"Anu", "Priya", "Ravi", "Meena"}
java_students = {"Ravi", "Meena", "Arun", "Kavi"}

union_result = python_students.union(java_students)
intersection_result = python_students.intersection(java_students)
difference_result = python_students.difference(java_students)

print("Python Students:", python_students)
print("Java Students:", java_students)
print("All Students:", union_result)
print("Students in Both Courses:", intersection_result)
print("Only Python Students:", difference_result)
print("Total Unique Students:", len(union_result))
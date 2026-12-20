# lists

#  example 1: Creating and Accessing a List

students = ["Anu", "Priya", "Kavi", "Ravi", "Meena"]

print("Student List:", students)
print("First Student:", students[0])
print("Second Student:", students[1])
print("Last Student:", students[-1])
print("Total Students:", len(students))
print("All Students:")

for student in students:
    print(student)

# example 2: Adding Elements to a List

fruits = ["Apple", "Banana", "Orange"]

print("Original List:", fruits)

fruits.append("Mango")
print("After Append:", fruits)

fruits.insert(1, "Grapes")
print("After Insert:", fruits)

new_fruits = ["Pineapple", "Papaya"]
fruits.extend(new_fruits)

print("After Extend:", fruits)
print("Total Fruits:", len(fruits))

# example 3: Removing Elements from a List

subjects = ["Python", "Java", "C", "HTML", "SQL"]

print("Original List:", subjects)

subjects.remove("C")
print("After Remove:", subjects)

removed_subject = subjects.pop()
print("Removed Subject:", removed_subject)
print("After Pop:", subjects)

del subjects[1]
print("After Delete:", subjects)

subjects.clear()
print("After Clear:", subjects)

# example 4: Sorting and Reversing a List

marks = [85, 67, 92, 74, 88, 56]

print("Original Marks:", marks)

marks.sort()
print("Ascending Order:", marks)

marks.sort(reverse=True)
print("Descending Order:", marks)

marks.reverse()
print("Reversed List:", marks)

print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))
print("Total Marks:", sum(marks))
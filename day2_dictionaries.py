# day 2 dictionares

# Example: Dictionary

student = {
    "name": "Anu",
    "age": 21,
    "department": "CSE",
    "college": "Engineering College",
    "mark": 90
}

print("Student Details:", student)
print("Name:", student["name"])
print("Age:", student["age"])
print("Department:", student["department"])
print("College:", student["college"])
print("Mark:", student["mark"])

if student["mark"] >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")

    example 2
# Creating and Accessing a Dictionary

student = {
    "name": "Anu",
    "age": 21,
    "department": "CSE",
    "college": "Engineering College",
    "mark": 90
}

print("Student Details:", student)
print("Student Name:", student["name"])
print("Student Age:", student["age"])
print("Department:", student["department"])
print("College:", student["college"])
print("Mark:", student["mark"])
print("Total Details:", len(student))

# example 3: Adding and Updating Dictionary Elements

employee = {
    "name": "Arun",
    "id": 101,
    "salary": 25000
}

print("Original Details:", employee)

employee["department"] = "IT"
print("After Adding Department:", employee)

employee["salary"] = 30000
print("After Updating Salary:", employee)

employee["experience"] = "2 Years"
print("After Adding Experience:", employee)

print("Employee Name:", employee["name"])
print("Updated Salary:", employee["salary"])

# example 4: Removing Dictionary Elements

student = {
    "name": "Priya",
    "age": 22,
    "department": "CSE",
    "mark": 85,
    "city": "Chennai"
}

print("Original Dictionary:", student)

student.pop("city")
print("After Pop:", student)

del student["age"]
print("After Delete:", student)

removed_item = student.popitem()
print("Removed Last Item:", removed_item)

print("Final Dictionary:", student)


# example 5: Dictionary Methods

product = {
    "product_name": "Laptop",
    "brand": "Dell",
    "price": 55000,
    "quantity": 5
}

print("Product Details:", product)
print("All Keys:", product.keys())
print("All Values:", product.values())
print("All Items:", product.items())

print("Product Information:")

for key, value in product.items():
    print(key, ":", value)
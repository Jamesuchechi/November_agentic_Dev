A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
print("Symmetric Difference:", A ^ B)

python_students = {"Uche", "David", "Ada", "John"}
web_students = {"Ada", "John", "Peter", "Mary"}

print("All students:", python_students | web_students)
print("Students in both classes:", python_students & web_students)
print("Python only:", python_students - web_students)
print("Web only:", web_students - python_students)
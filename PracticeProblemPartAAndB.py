info = [
    ("Alice", "Math"),
    ("Bob", "Science"),
    ("Alice","Science"),
    ("Charlie", "Math"),
    ("Bob", "Math"),
    ("Alice", "English"),
    ("Charlie", "English"),
]

unique_courses = set() # Create an empty set to store unique courses

for courses in info:
    unique_courses.add(courses[1]) # Add the course to the set

print(unique_courses) # Print the unique courses

for students,courses in info:
    if courses == "English": # Check if the course is English
        print(students) # Print the name of the student taking the English course
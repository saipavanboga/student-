name = input("Enter Student Name: ")
age = int(input("Enter Student Age: "))
mobile = input("Enter Student Mobile Number: ")
email = input("Enter Student Email: ")
department = input("Enter Student Department: ")
roll_number = input("Enter Roll Number: ")
city = input("Enter City: ")
print("\n*** Student Marks ***")
python_marks = int(float(input("Enter Python Marks: ")))
java_marks = int(float(input("Enter Java Marks: ")))
db_marks = int(float(input("Enter Data Base Marks: ")))
ds_marks = int(float(input("Enter Data Science Marks: ")))
web_marks = int(float(input("Enter Web Development Marks: ")))
total = python_marks + java_marks + db_marks + ds_marks + web_marks
average = total / 5
pass_all = (
    python_marks >= 35 and
    java_marks >= 35 and
    db_marks >= 35 and
    ds_marks >= 35 and
    web_marks >= 35
)
if not pass_all:
    result = "Fail"
    grade = "Fail"
else:
    result = "Pass"
    
    if average >= 75:
        grade = "Distinction"
    elif average >= 60:
        grade = "First Class"
    elif average >= 50:
        grade = "Second Class"
    else:
        grade = "Pass"
print("\nStudent personal information:\n")
print(f"Full Name: {name}")
print(f"Age: {age}")
print(f"Mobile Number: {mobile}")
print(f"Email Id: {email}")
print(f"Department: {department}")
print(f"Roll Number: {roll_number}")
print(f"City: {city}")

print("\nStudent Marks for 5 subjects:\n")
print(f"Python: {python_marks}, Java: {java_marks}, Database: {db_marks}, Data Science: {ds_marks}, Web Development: {web_marks}")

print(f"\nTotal Marks: {total}, Average Marks: {average:.2f}, Result: {result}, Grade: {grade}")
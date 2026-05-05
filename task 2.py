name = input("Enter Student Name: ")
total_days = int(input("Enter Total Working Days: "))
attended_days = int(input("Enter Number of Days Attended: "))
attendance_percentage = (attended_days / total_days) * 100
if attendance_percentage >= 75:
    status = "Eligible"

elif 65 <= attendance_percentage < 75:
    status = "Permission Required"
    medical = input("Whether a medical certificate is submitted (Yes/No): ")
    if medical.lower() == "yes":
        status += " (Medical Certificate Accepted)"
    else:
        status += " (Medical Certificate Not Submitted)"
else:
    status = "The student is not eligible for exams under any condition."
print("\n--- Student Attendance Summary ---")
print("Student Full Name:", name)
print("Total Working Days:", total_days)
print("Attended Days:", attended_days)
print("Attendance Percentage: {:.2f} %".format(attendance_percentage))
print("Exam Eligibility:", status)
# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 1
# Question Number: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
    students.append((roll, name, marks))

print("\n--- STUDENT GRADEBOOK ---")
results = []
subject_totals = [0.0] * 4
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        passed_all += 1

    for j, mark in enumerate(marks):
        subject_totals[j] += mark

    results.append((name, total, percentage, grade))
    print(f"{roll} | {name:15} | Total: {total:6.1f}/400 | Percentage: {percentage:5.1f}% | Grade: {grade}")

if students:
    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    ranking = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
    averages = [total / n for total in subject_totals]

    print("\nClass topper:", topper[0], f"({topper[2]:.1f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.1f}%)")
    print("Subject-wise averages:", [round(x, 2) for x in averages])
    print("Students passing all subjects:", passed_all)
    print("Ranked student names:", ranking)
else:
    print("No student records entered.")

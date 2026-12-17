# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

data = []
names = ["Aarav", "Diya", "Kabir", "Meera", "Rohan", "Anaya", "Vivaan", "Sara",
         "Ishaan", "Myra", "Aditya", "Tara", "Arjun", "Kiara", "Dev", "Nisha",
         "Reyansh", "Aisha", "Krish", "Ira"]
for i, name in enumerate(names):
    marks = [
        55 + (i * 7) % 46,
        50 + (i * 9) % 50,
        48 + (i * 11) % 53,
        52 + (i * 5) % 49,
        45 + (i * 13) % 56,
    ]
    data.append([name] + marks)

df = pd.DataFrame(data, columns=["Name", "Python", "Maths", "English", "DBMS", "Computer"])
subjects = ["Python", "Maths", "English", "DBMS", "Computer"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:")
print(averages.round(2))
print("\nGrade distribution:")
print(grade_counts)

# Chart 1: subject-wise average marks
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.legend()
ax.bar_label(bars, fmt="%.1f")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "subject_average_bar.png", dpi=300)
plt.close(fig)

# Chart 2: percentage grade distribution
fig, ax = plt.subplots(figsize=(7, 6))
nonzero = grade_counts[grade_counts > 0]
explode = [0.08 if value == nonzero.max() else 0 for value in nonzero]
ax.pie(nonzero, labels=nonzero.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(nonzero.index, title="Grades")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "grade_distribution_pie.png", dpi=300)
plt.close(fig)

# Chart 3: overall percentage histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv(OUTPUT_DIR / "student_performance.csv", index=False)
print("\nSaved 3 chart images and student_performance.csv.")

import pandas as pd
import matplotlib.pyplot as plt
import os

# Create graphs folder if it doesn't exist
os.makedirs("graphs", exist_ok=True)

# Read student data
data = pd.read_csv("data/students.csv")

# Calculate average marks
subjects = ["Python", "Mathematics", "AI", "DSA"]
data["Average"] = data[subjects].mean(axis=1)

# Create student average chart
plt.figure(figsize=(8, 5))

plt.bar(data["Name"], data["Average"])

for i, value in enumerate(data["Average"]):
    plt.text(i, value + 1, round(value, 2), ha="center")

plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")

plt.savefig("graphs/student_averages.png")
plt.show()

# Subject-wise performance charts
for subject in subjects:
    plt.figure(figsize=(8, 5))

    plt.bar(data["Name"], data[subject])

    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.title(subject + " Performance")

    plt.savefig(f"graphs/{subject.lower()}_performance.png")
    plt.show()

# Assign grades
def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "F"

data["Grade"] = data["Average"].apply(assign_grade)

# Grade distribution chart
grade_order = ["A+", "A", "B", "C", "F"]

grade_counts = data["Grade"].value_counts()
grade_counts = grade_counts.reindex(grade_order, fill_value=0)

plt.figure(figsize=(8, 5))

plt.bar(grade_counts.index, grade_counts.values)

for i, value in enumerate(grade_counts.values):
    plt.text(i, value + 0.05, value, ha="center")

plt.xlabel("Grades")
plt.ylabel("Number of Students")
plt.title("Grade Distribution")

plt.savefig("graphs/grade_distribution.png")
plt.show()

print("All graphs saved successfully in the graphs folder!")

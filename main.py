import pandas as pd

# Load student dataset
data = pd.read_csv("data/students.csv")

# Display the dataset
print("STUDENT PERFORMANCE ANALYZER")
print("--------------------------------")

print(data)

# Calculate average marks
subjects = ["Python", "Mathematics", "AI", "DSA"]

data["Average"] = data[subjects].mean(axis=1)

# Identify students needing improvement
weak_students = data[data["Average"] < 70]

print("\nStudents Needing Improvement:")

if not weak_students.empty:
    print(weak_students[["Name", "Average"]])
else:
    print("All students are performing well!")

# Calculate overall class average
class_average = data["Average"].mean()

print("\nOverall Class Average:")
print(round(class_average, 2))

# Function to assign grades
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


# Apply grades to all students
data["Grade"] = data["Average"].apply(calculate_grade)

print("\nStudent Grades:")
print(data[["Name", "Average", "Grade"]])

# Display student averages
print("\nStudent Average Marks:")
print(data[["Name", "Average"]])

# Find the topper
topper = data.loc[data["Average"].idxmax()]

print("\nTop Performing Student:")
print(topper["Name"])

print("Average:", round(topper["Average"], 2))

# Find topper in each subject
print("\nSUBJECT-WISE TOPPERS")

for subject in subjects:

    topper_index = data[subject].idxmax()

    topper_name = data.loc[topper_index, "Name"]

    highest_marks = data[subject].max()

    print(subject, ":", topper_name, "-", highest_marks)

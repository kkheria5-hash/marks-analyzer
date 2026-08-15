import pandas as pd
import matplotlib.pyplot as plt

from utils import calculate_grade

data = pd.read_csv("../data/students.csv")

subjects = ["Math", "Science", "English", "Computer"]

data["Total"] = data[subjects].sum(axis=1)
data["Percentage"] = data["Total"] / (len(subjects) * 100) * 100


subject_averages = data[subjects].mean()

plt.figure(figsize=(8, 5))
subject_averages.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("../visualizations/subject_average.png")
plt.close()


sorted_data = data.sort_values("Percentage", ascending=False)

plt.figure(figsize=(12, 6))
plt.bar(sorted_data["Name"], sorted_data["Percentage"])

plt.title("Student Performance")
plt.xlabel("Student")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=45)
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("../visualizations/student_performance.png")
plt.close()



plt.figure(figsize=(8, 5))
plt.scatter(data["Attendance"], data["Percentage"])

plt.title("Attendance vs Student Performance")
plt.xlabel("Attendance (%)")
plt.ylabel("Percentage (%)")

plt.xlim(60, 105)
plt.ylim(0, 100)

plt.tight_layout()
plt.savefig("../visualizations/attendance_vs_performance.png")
plt.close()


data["Grade"] = data["Percentage"].apply(calculate_grade)

grade_counts = data["Grade"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
plt.bar(grade_counts.index, grade_counts.values)

plt.title("Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("../visualizations/grade_distribution.png")
plt.close()


print("All visualizations created successfully!")
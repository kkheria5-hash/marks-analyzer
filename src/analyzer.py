import pandas as pd

from utils import calculate_grade, calculate_result
data = pd.read_csv("../data/students.csv")


subjects = ["Math", "Science", "English", "Computer"]


data["Total"] = data[subjects].sum(axis=1)
data["Percentage"] = data["Total"] / (len(subjects) * 100) * 100

data["Grade"] = data["Percentage"].apply(calculate_grade)
data["Result"] = data["Percentage"].apply(calculate_result)

print("\n--- Student Results ---")
print(
    data[
        ["Name", "Total", "Percentage", "Grade", "Result", "Attendance"]
    ].to_string(index=False)
)


class_average = data["Percentage"].mean()
highest_percentage = data["Percentage"].max()
lowest_percentage = data["Percentage"].min()

top_student = data.loc[data["Percentage"].idxmax(), "Name"]

pass_count = (data["Result"] == "Pass").sum()
fail_count = (data["Result"] == "Fail").sum()


print("\n--- Class Statistics ---")
print(f"Class Average: {class_average:.2f}%")
print(f"Highest Percentage: {highest_percentage:.2f}%")
print(f"Lowest Percentage: {lowest_percentage:.2f}%")
print(f"Top Student: {top_student}")
print(f"Students Passed: {pass_count}")
print(f"Students Failed: {fail_count}")


subject_averages = data[subjects].mean()

best_subject = subject_averages.idxmax()
weakest_subject = subject_averages.idxmin()

print("\n--- Subject-wise Analysis ---")
print(subject_averages.to_string())

print(f"\nBest Performing Subject: {best_subject}")
print(f"Weakest Performing Subject: {weakest_subject}")


correlations = data[
    subjects + ["Attendance", "Percentage"]
].corr()["Percentage"].sort_values(ascending=False)

print("\n--- Correlation with Overall Percentage ---")
print(correlations.to_string())
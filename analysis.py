from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "students.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
subjects = ["Maths", "Science", "English"]

df["Total_Marks"] = df[subjects].sum(axis=1)
df["Average_Marks"] = df[subjects].mean(axis=1).round(2)

top_student = df.loc[df["Average_Marks"].idxmax()]
lowest_student = df.loc[df["Average_Marks"].idxmin()]

subject_averages = df[subjects].mean().round(2)
subject_averages.to_csv(OUT / "subject_averages.csv", header=["Average_Marks"])

df.to_csv(OUT / "student_analysis.csv", index=False)

summary = pd.DataFrame({
    "Metric": [
        "Number of Students", "Overall Average Marks",
        "Highest Average Marks", "Highest Performing Student",
        "Lowest Average Marks", "Lowest Performing Student",
        "Average Attendance"
    ],
    "Value": [
        len(df), round(df["Average_Marks"].mean(), 2),
        round(top_student["Average_Marks"], 2), top_student["Student"],
        round(lowest_student["Average_Marks"], 2), lowest_student["Student"],
        round(df["Attendance"].mean(), 2)
    ]
})
summary.to_csv(OUT / "summary.csv", index=False)

plt.figure(figsize=(10, 5))
plt.bar(df["Student"], df["Average_Marks"])
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.title("Average Marks by Student")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUT / "average_marks_by_student.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 5))
plt.bar(subject_averages.index, subject_averages.values)
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.title("Average Marks by Subject")
plt.tight_layout()
plt.savefig(OUT / "subject_comparison.png", dpi=150)
plt.close()

plt.figure(figsize=(7, 5))
plt.scatter(df["Attendance"], df["Average_Marks"])
plt.xlabel("Attendance (%)")
plt.ylabel("Average Marks")
plt.title("Attendance vs Average Marks")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(OUT / "attendance_vs_marks.png", dpi=150)
plt.close()

print("Analysis completed successfully.")
print(f"Top student: {top_student['Student']} ({top_student['Average_Marks']:.2f} average)")
print(f"Overall average: {df['Average_Marks'].mean():.2f}")

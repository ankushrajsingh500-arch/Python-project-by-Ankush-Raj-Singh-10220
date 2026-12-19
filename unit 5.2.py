import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["A","B","C","D","E","F","G","H","I","J",
             "K","L","M","N","O","P","Q","R","S","T"],
    "Python": [80,70,90,60,85,75,65,95,55,88,72,68,92,78,81,66,89,74,83,91],
    "Java":   [75,80,85,65,90,70,60,88,50,82,78,72,95,76,84,69,87,73,80,92],
    "Math":   [70,75,80,55,85,65,72,90,60,78,82,68,88,74,86,70,91,77,83,89],
    "C":      [85,72,88,62,80,78,68,92,58,84,75,70,90,79,82,67,86,76,81,94],
    "English":[78,82,75,60,88,73,65,90,55,80,76,69,93,77,85,71,89,74,84,92]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Math", "C", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)
print("\nSubject Averages:")
print(df[subjects].mean())

# Grade distribution
grades = df["Grade"].value_counts()

# Bar Chart
plt.figure()
df[subjects].mean().plot(kind="bar")
plt.title("Subject Average Marks")
plt.ylabel("Average Marks")
plt.xlabel("Subjects")
plt.grid()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Pie Chart
plt.figure()
plt.pie(grades, labels=grades.index, autopct="%1.1f%%",
        explode=[0.1] + [0]*(len(grades)-1))
plt.title("Grade Distribution")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Histogram
plt.figure()
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll 3 charts saved successfully!")
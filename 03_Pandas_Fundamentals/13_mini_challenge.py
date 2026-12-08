import pandas as pd


# ============================================================
# MINI CHALLENGE — Student Score Analysis (Pandas)
# ============================================================
#
# Question:
#
# Create a DataFrame for the following student scores:
#
#              Math    Physics    Chemistry
# Student 1     80       75          90
# Student 2     65       88          72
# Student 3     92       95          89
# Student 4     70       60          68
#
# Then perform:
#
# 1. Inspect the dataset (shape, info, describe)
# 2. Add "Total" and "Average" columns
# 3. Filter students whose Average is above 80
# 4. Sort students by Average in descending order
# 5. Rename columns to lowercase
# 6. Find the subject with the highest average score


# ============================================================
# SOLUTION
# ============================================================

scores = pd.DataFrame(
    {
        "Math": [80, 65, 92, 70],
        "Physics": [75, 88, 95, 60],
        "Chemistry": [90, 72, 89, 68]
    },
    index=["Student 1", "Student 2", "Student 3", "Student 4"]
)

print("Scores :\n", scores, "\n")

# Output :
# Scores :
#            Math  Physics  Chemistry
# Student 1    80       75         90
# Student 2    65       88         72
# Student 3    92       95         89
# Student 4    70       60         68


# ============================================================
# 1. Inspect the dataset
# ============================================================

print("Shape :", scores.shape)
print("Summary statistics :\n", scores.describe(), "\n")

# Output :
# Shape : (4, 3)
# Summary statistics :
#            Math    Physics  Chemistry
# count   4.00000   4.000000   4.000000
# mean   76.75000  79.500000  79.750000
# std    11.92686  15.416441  11.383468
# min    65.00000  60.000000  68.000000
# 25%    68.75000  71.250000  71.000000
# 50%    75.00000  81.500000  80.500000
# 75%    83.00000  89.750000  89.250000
# max    92.00000  95.000000  90.000000


# ============================================================
# 2. Add Total and Average columns
# ============================================================

scores["Total"] = scores[["Math", "Physics", "Chemistry"]].sum(axis=1)
scores["Average"] = scores[["Math", "Physics", "Chemistry"]].mean(axis=1).round(2)

print("With Total and Average :\n", scores, "\n")

# Output :
# With Total and Average :
#            Math  Physics  Chemistry  Total  Average
# Student 1    80       75         90    245    81.67
# Student 2    65       88         72    225    75.00
# Student 3    92       95         89    276    92.00
# Student 4    70       60         68    198    66.00


# ============================================================
# 3. Filter students whose Average is above 80
# ============================================================

top_students = scores[scores["Average"] > 80]

print("Students above 80 average :\n", top_students, "\n")

# Output :
# Students above 80 average :
#            Math  Physics  Chemistry  Total  Average
# Student 1    80       75         90    245    81.67
# Student 3    92       95         89    276    92.00


# ============================================================
# 4. Sort students by Average (descending)
# ============================================================

ranked_students = scores.sort_values(by="Average", ascending=False)

print("Ranked students :\n", ranked_students, "\n")

# Output :
# Ranked students :
#            Math  Physics  Chemistry  Total  Average
# Student 3    92       95         89    276    92.00
# Student 1    80       75         90    245    81.67
# Student 2    65       88         72    225    75.00
# Student 4    70       60         68    198    66.00


# ============================================================
# 5. Rename columns to lowercase
# ============================================================

scores.columns = scores.columns.str.lower()

print("Lowercase columns :", list(scores.columns), "\n")

# Output :
# Lowercase columns : ['math', 'physics', 'chemistry', 'total', 'average']


# ============================================================
# 6. Subject with the highest average score
# ============================================================

subject_averages = scores[["math", "physics", "chemistry"]].mean()
best_subject = subject_averages.idxmax()

print("Subject averages :\n", subject_averages)
print("Subject with highest average :", best_subject, "\n")

# Output :
# Subject averages :
# math         76.75
# physics      79.50
# chemistry    79.75
# dtype: float64
# Subject with highest average : chemistry

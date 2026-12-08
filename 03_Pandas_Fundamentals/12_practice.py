import pandas as pd


# ============================================================
# EXERCISE 1 — Series & DataFrame Creation
# ============================================================
#
# Question:
# Create a Pandas Series for subject marks:
# Math: 88, Physics: 92, Chemistry: 85
#
# Then create a DataFrame with columns:
# Name, Department, Age, Score


# Solution:

marks = pd.Series({"Math": 88, "Physics": 92, "Chemistry": 85})
print("Series :\n", marks, "\n")

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Department": ["AI", "Data", "AI", "ML", "Data"],
    "Age": [22, 25, 23, 27, 24],
    "Score": ["88", "92", "79", "95", "84"]
})
print("DataFrame :\n", df, "\n")

# Output :
# Series :
# Math         88
# Physics      92
# Chemistry    85
# dtype: int64
#
# DataFrame :
#       Name Department  Age Score
# 0    Alice         AI   22    88
# 1      Bob       Data   25    92
# 2  Charlie         AI   23    79
# 3    Diana         ML   27    95
# 4      Eve       Data   24    84


# ============================================================
# EXERCISE 2 — Inspecting & Changing Data Types
# ============================================================
#
# Question:
# 1. View the first 3 rows using head()
# 2. Check data types using dtypes
# 3. Convert the Score column from string to integer


# Solution:

print("First 3 rows :\n", df.head(3), "\n")
print("Before conversion :\n", df.dtypes, "\n")

df["Score"] = df["Score"].astype(int)
print("After conversion :\n", df.dtypes, "\n")

# Output :
# First 3 rows :
#       Name Department  Age Score
# 0    Alice         AI   22    88
# 1      Bob       Data   25    92
# 2  Charlie         AI   23    79
#
# After conversion :
# Name            str
# Department      str
# Age           int64
# Score         int64
# dtype: object


# ============================================================
# EXERCISE 3 — Selecting with loc & iloc
# ============================================================
#
# Question:
# 1. Select the Name and Score columns
# 2. Use loc to get rows 1 to 3 and columns Name to Age
# 3. Use iloc to get the last 2 rows and first 2 columns


# Solution:

print("Name & Score :\n", df[["Name", "Score"]], "\n")
print("loc[1:3, 'Name':'Age'] :\n", df.loc[1:3, "Name":"Age"], "\n")
print("iloc[-2:, :2] :\n", df.iloc[-2:, :2], "\n")

# Output :
# Name & Score :
#       Name  Score
# 0    Alice     88
# 1      Bob     92
# 2  Charlie     79
# 3    Diana     95
# 4      Eve     84
#
# loc[1:3, 'Name':'Age'] :
#       Name Department  Age
# 1      Bob       Data   25
# 2  Charlie         AI   23
# 3    Diana         ML   27
#
# iloc[-2:, :2] :
#     Name Department
# 3  Diana         ML
# 4    Eve       Data


# ============================================================
# EXERCISE 4 — Filtering & Sorting
# ============================================================
#
# Question:
# 1. Filter rows where Department is "AI" or "ML" and Score >= 85
# 2. Sort the filtered result by Score in descending order


# Solution:

filtered = df[df["Department"].isin(["AI", "ML"]) & (df["Score"] >= 85)]
sorted_result = filtered.sort_values(by="Score", ascending=False)

print("Filtered & Sorted :\n", sorted_result, "\n")

# Output :
# Filtered & Sorted :
#     Name Department  Age  Score
# 3  Diana         ML   27     95
# 0  Alice         AI   22     88


# ============================================================
# EXERCISE 5 — Add, Rename & Remove Columns
# ============================================================
#
# Question:
# 1. Add a Boolean column "Passed" where Score >= 85
# 2. Rename "Department" to "Dept"
# 3. Remove the "Age" column


# Solution:

df["Passed"] = df["Score"] >= 85
df = df.rename(columns={"Department": "Dept"})
df = df.drop(columns=["Age"])

print("Updated DataFrame :\n", df, "\n")

# Output :
# Updated DataFrame :
#       Name  Dept  Score  Passed
# 0    Alice    AI     88    True
# 1      Bob  Data     92    True
# 2  Charlie    AI     79   False
# 3    Diana    ML     95    True
# 4      Eve  Data     84   False

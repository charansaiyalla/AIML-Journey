import pandas as pd

df = pd.DataFrame({
    "Student Name": ["Alice", "Bob", "Charlie"],
    "Math Score": [85, 78, 92],
    "Physics Score": [90, 82, 95]
})


# To rename specific columns
    # use .rename(columns={"old": "new"})
df_renamed = df.rename(columns={
    "Student Name": "name",
    "Math Score": "math"
})

print("Renamed specific columns :\n", df_renamed, "\n")
    # Output :
    # Renamed specific columns :
    #       name  math  Physics Score
    # 0    Alice    85             90
    # 1      Bob    78             82
    # 2  Charlie    92             95


# To rename all columns at once
    # assign a new list to df.columns
df_all = df.copy()
df_all.columns = ["student", "math", "physics"]

print("Renamed all columns :\n", df_all, "\n")
    # Output :
    # Renamed all columns :
    #    student  math  physics
    # 0    Alice    85       90
    # 1      Bob    78       82
    # 2  Charlie    92       95


# To clean and standardize column names automatically
    # use .columns.str methods (common in data cleaning pipelines)
df_clean = df.copy()
df_clean.columns = df_clean.columns.str.strip().str.lower().str.replace(" ", "_")

print("Standardized columns :", list(df_clean.columns), "\n")
    # Output : Standardized columns : ['student_name', 'math_score', 'physics_score']


# To apply a function to every column name
    # pass a function to .rename(columns=func)
df_upper = df.rename(columns=str.upper)

print("Uppercase columns :", list(df_upper.columns), "\n")
    # Output : Uppercase columns : ['STUDENT NAME', 'MATH SCORE', 'PHYSICS SCORE']

import pandas as pd

df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "Diana"],
        "Math": [85, 78, 92, 88],
        "Physics": [90, 82, 95, 84],
        "Chemistry": [88, 76, 91, 89]
    },
    index=["S1", "S2", "S3", "S4"]
)


# ============================================================
# 1. loc — Label-based selection (inclusive of end label)
# ============================================================

# To select a single row by its index label
    # use df.loc[label]
print("Row S2 :\n", df.loc["S2"], "\n")
    # Output :
    # Row S2 :
    # Name         Bob
    # Math          78
    # Physics       82
    # Chemistry     76
    # Name: S2, dtype: object


# To select specific rows and columns using labels
    # use df.loc[row_labels, column_labels]
print("S1 & S3 Math/Physics :\n", df.loc[["S1", "S3"], ["Name", "Math", "Physics"]], "\n")
    # Output :
    # S1 & S3 Math/Physics :
    #        Name  Math  Physics
    # S1    Alice    85       90
    # S3  Charlie    92       95


# To slice rows and columns by labels (stop label IS included)
    # use df.loc[start_row:end_row, start_col:end_col]
print("Slice S1 to S3 :\n", df.loc["S1":"S3", "Name":"Physics"], "\n")
    # Output :
    # Slice S1 to S3 :
    #        Name  Math  Physics
    # S1    Alice    85       90
    # S2      Bob    78       82
    # S3  Charlie    92       95


# ============================================================
# 2. iloc — Integer position-based selection (stop is excluded)
# ============================================================

# To select a single row by integer position
    # use df.iloc[row_index]
print("First row (iloc[0]) :\n", df.iloc[0], "\n")
    # Output :
    # First row (iloc[0]) :
    # Name         Alice
    # Math            85
    # Physics         90
    # Chemistry       88
    # Name: S1, dtype: object


# To select a single cell by row and column positions
    # use df.iloc[row_pos, col_pos]
print("Row 2, Col 1 :", df.iloc[2, 1], "\n")
    # Output : Row 2, Col 1 : 92


# To slice rows and columns by integer positions (stop index is excluded)
    # use df.iloc[start:stop, start:stop]
print("Rows 1:3, Cols 0:3 :\n", df.iloc[1:3, 0:3], "\n")
    # Output :
    # Rows 1:3, Cols 0:3 :
    #        Name  Math  Physics
    # S2      Bob    78       82
    # S3  Charlie    92       95


# To update a specific value safely
    # use df.loc[row_label, col_label] = new_value
df.loc["S2", "Math"] = 80

print("Updated S2 Math :", df.loc["S2", "Math"], "\n")
    # Output : Updated S2 Math : 80

import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 78, 92],
    "Physics": [90, 82, 95]
})


# To add a new column with a constant value
    # assign directly: df["new_col"] = value
df["Program"] = "AIML"

print("Added constant column :\n", df, "\n")
    # Output :
    # Added constant column :
    #       Name  Math  Physics Program
    # 0    Alice    85       90    AIML
    # 1      Bob    78       82    AIML
    # 2  Charlie    92       95    AIML


# To add a calculated column from existing columns
    # perform vectorized arithmetic between columns
df["Total"] = df["Math"] + df["Physics"]
df["Average"] = df["Total"] / 2

print("Added Total and Average :\n", df, "\n")
    # Output :
    # Added Total and Average :
    #       Name  Math  Physics Program  Total  Average
    # 0    Alice    85       90    AIML    175     87.5
    # 1      Bob    78       82    AIML    160     80.0
    # 2  Charlie    92       95    AIML    187     93.5


# To add a conditional column
    # use np.where(condition, true_val, false_val)
df["Status"] = np.where(df["Average"] >= 85, "Distinction", "Pass")

print("Added conditional Status :\n", df, "\n")
    # Output :
    # Added conditional Status :
    #       Name  Math  Physics Program  Total  Average       Status
    # 0    Alice    85       90    AIML    175     87.5  Distinction
    # 1      Bob    78       82    AIML    160     80.0         Pass
    # 2  Charlie    92       95    AIML    187     93.5  Distinction


# To insert a column at a specific position
    # use .insert(loc, column, value)
df.insert(1, "ID", [101, 102, 103])

print("Inserted ID at position 1 :\n", df, "\n")
    # Output :
    # Inserted ID at position 1 :
    #       Name   ID  Math  Physics Program  Total  Average       Status
    # 0    Alice  101    85       90    AIML    175     87.5  Distinction
    # 1      Bob  102    78       82    AIML    160     80.0         Pass
    # 2  Charlie  103    92       95    AIML    187     93.5  Distinction


# To add columns without modifying the original DataFrame
    # use .assign() — returns a new DataFrame
df_new = df.assign(Bonus=df["Total"] + 5)

print("With Bonus via .assign() :\n", df_new[["Name", "Total", "Bonus"]], "\n")
    # Output :
    # With Bonus via .assign() :
    #       Name  Total  Bonus
    # 0    Alice    175    180
    # 1      Bob    160    165
    # 2  Charlie    187    192


# To remove one or more columns
    # use .drop(columns=[...])
df_dropped = df.drop(columns=["Program", "Status"])

print("After dropping Program and Status :\n", df_dropped, "\n")
    # Output :
    # After dropping Program and Status :
    #     ID     Name  Math  Physics  Total  Average
    # 0  101    Alice    85       90    175     87.5
    # 1  102      Bob    78       82    160     80.0
    # 2  103  Charlie    92       95    187     93.5


# To remove a column in-place and retrieve it
    # use .pop("column_name")
popped_id = df.pop("ID")

print("Popped IDs :", list(popped_id))
print("Remaining columns :", list(df.columns), "\n")
    # Output :
    # Popped IDs : [101, 102, 103]
    # Remaining columns : ['Name', 'Math', 'Physics', 'Program', 'Total', 'Average', 'Status']

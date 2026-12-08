import numpy as np
import pandas as pd

# A DataFrame is a 2D labeled table with rows and columns (like a spreadsheet).

# To create a DataFrame from a dictionary of lists
    # keys become column names, lists become column values
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [22, 24, 21],
    "Score": [88, 92, 85]
}

df = pd.DataFrame(data)

print(df, "\n")
    # Output :
    #       Name  Age  Score
    # 0    Alice   22     88
    # 1      Bob   24     92
    # 2  Charlie   21     85


# To create a DataFrame with custom row index labels
    # use index=[...]
df = pd.DataFrame(data, index=["S1", "S2", "S3"])

print(df, "\n")
    # Output :
    #        Name  Age  Score
    # S1    Alice   22     88
    # S2      Bob   24     92
    # S3  Charlie   21     85


# To create a DataFrame from a list of dictionaries
    # each dictionary represents one row
records = [
    {"Product": "Laptop", "Price": 60000, "Stock": 10},
    {"Product": "Mouse", "Price": 500, "Stock": 50},
    {"Product": "Keyboard", "Price": 1500, "Stock": 30}
]

df_records = pd.DataFrame(records)

print(df_records, "\n")
    # Output :
    #     Product  Price  Stock
    # 0    Laptop  60000     10
    # 1     Mouse    500     50
    # 2  Keyboard   1500     30


# To create a DataFrame from a 2D NumPy array
    # pass columns=[...] and optional index=[...]
arr = np.array([
    [80, 75, 90],
    [65, 88, 72],
    [92, 95, 89]
])

df_scores = pd.DataFrame(
    arr,
    index=["Student 1", "Student 2", "Student 3"],
    columns=["Math", "Physics", "Chemistry"]
)

print(df_scores, "\n")
    # Output :
    #            Math  Physics  Chemistry
    # Student 1    80       75         90
    # Student 2    65       88         72
    # Student 3    92       95         89


# To create a DataFrame from a dictionary of Series
    # Series are aligned by their index labels
s1 = pd.Series([80, 90], index=["Alice", "Bob"])
s2 = pd.Series([85, 88], index=["Alice", "Bob"])

df_series = pd.DataFrame({"Math": s1, "Science": s2})

print(df_series, "\n")
    # Output :
    #        Math  Science
    # Alice    80       85
    # Bob      90       88


# To inspect DataFrame structure attributes
    # use .shape, .columns, .index, .dtypes
print("Shape :", df.shape)
print("Columns :", list(df.columns))
print("Index :", list(df.index))
print("Dtypes :\n", df.dtypes, "\n")
    # Output :
    # Shape : (3, 3)
    # Columns : ['Name', 'Age', 'Score']
    # Index : ['S1', 'S2', 'S3']
    # Dtypes :
    # Name       str
    # Age      int64
    # Score    int64
    # dtype: object

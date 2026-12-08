import pandas as pd

# Sample dataset for inspection
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace"],
    "Department": ["AI", "Data", "AI", "ML", "Data", "AI", "ML"],
    "Age": [22, 25, 23, 27, 24, 29, 26],
    "Score": [88, 92, 79, 95, 84, 91, 87]
})


# To view the first few rows of a DataFrame
    # use .head(n) — defaults to 5 rows
print("Head (3 rows) :\n", df.head(3), "\n")
    # Output :
    # Head (3 rows) :
    #       Name Department  Age  Score
    # 0    Alice         AI   22     88
    # 1      Bob       Data   25     92
    # 2  Charlie         AI   23     79


# To view the last few rows of a DataFrame
    # use .tail(n) — defaults to 5 rows
print("Tail (2 rows) :\n", df.tail(2), "\n")
    # Output :
    # Tail (2 rows) :
    #     Name Department  Age  Score
    # 5  Frank         AI   29     91
    # 6  Grace         ML   26     87


# To inspect column names, non-null counts, data types, and memory usage
    # use .info()
print("Info :")
df.info()
print()
    # Output :
    # <class 'pandas.DataFrame'>
    # RangeIndex: 7 entries, 0 to 6
    # Data columns (total 4 columns):
    #  #   Column      Non-Null Count  Dtype
    # ---  ------      --------------  -----
    #  0   Name        7 non-null      str
    #  1   Department  7 non-null      str
    #  2   Age         7 non-null      int64
    #  3   Score       7 non-null      int64
    # dtypes: int64(2), str(2)
    # memory usage: 356.0 bytes


# To generate summary statistics for numerical columns
    # use .describe()
print("Describe (numeric) :\n", df.describe(), "\n")
    # Output :
    # Describe (numeric) :
    #              Age      Score
    # count   7.000000   7.000000
    # mean   25.142857  88.000000
    # std     2.410295   5.354126
    # min    22.000000  79.000000
    # 25%    23.500000  85.500000
    # 50%    25.000000  88.000000
    # 75%    26.500000  91.500000
    # max    29.000000  95.000000


# To generate summary statistics for all columns including text
    # use .describe(include="all")
print("Describe (all) :\n", df.describe(include="all"), "\n")
    # Output :
    # Describe (all) :
    #          Name Department        Age      Score
    # count       7          7   7.000000   7.000000
    # unique      7          3        NaN        NaN
    # top     Alice         AI        NaN        NaN
    # freq        1          3        NaN        NaN
    # mean      NaN        NaN  25.142857  88.000000
    # std       NaN        NaN   2.410295   5.354126
    # min       NaN        NaN  22.000000  79.000000
    # 25%       NaN        NaN  23.500000  85.500000
    # 50%       NaN        NaN  25.000000  88.000000
    # 75%       NaN        NaN  26.500000  91.500000
    # max       NaN        NaN  29.000000  95.000000


# To count unique category occurrences in a column
    # use .value_counts()
print("Department counts :\n", df["Department"].value_counts(), "\n")
    # Output :
    # Department counts :
    # Department
    # AI      3
    # Data    2
    # ML      2
    # Name: count, dtype: int64

import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Age": [22, 25, 23, 27, 24],
    "City": ["Delhi", "Mumbai", "Pune", "Chennai", "Bengaluru"],
    "Score": [88, 92, 79, 95, 84]
})


# To select a single column (returns a Series)
    # use df["column_name"]
names = df["Name"]

print(names)
print("Type :", type(names), "\n")
    # Output :
    # 0      Alice
    # 1        Bob
    # 2    Charlie
    # 3      Diana
    # 4        Eve
    # Name: Name, dtype: str
    # Type : <class 'pandas.Series'>


# To select multiple columns (returns a DataFrame)
    # pass a list of column names: df[["col1", "col2"]]
subset = df[["Name", "Score"]]

print(subset)
print("Type :", type(subset), "\n")
    # Output :
    #       Name  Score
    # 0    Alice     88
    # 1      Bob     92
    # 2  Charlie     79
    # 3      Diana     95
    # 4      Eve     84
    # Type : <class 'pandas.DataFrame'>


# To select a single column as a DataFrame instead of a Series
    # pass a single-item list: df[["Name"]]
name_df = df[["Name"]]

print("Type :", type(name_df), "| Shape :", name_df.shape, "\n")
    # Output : Type : <class 'pandas.DataFrame'> | Shape : (5, 1)


# To select rows by position slicing
    # use df[start:stop]
print("Rows 1 to 3 :\n", df[1:4], "\n")
    # Output :
    # Rows 1 to 3 :
    #       Name  Age     City  Score
    # 1      Bob   25   Mumbai     92
    # 2  Charlie   23     Pune     79
    # 3    Diana   27  Chennai     95


# To select specific rows and specific columns together
    # chain slicing with column list or use .loc / .iloc (preferred)
print("First 3 names and cities :\n", df[["Name", "City"]][:3], "\n")
    # Output :
    # First 3 names and cities :
    #       Name    City
    # 0    Alice   Delhi
    # 1      Bob  Mumbai
    # 2  Charlie    Pune

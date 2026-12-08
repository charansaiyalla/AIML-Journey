import pandas as pd

# A Series is a 1D labeled array capable of holding any data type.
s = pd.Series([10, 20, 30, 40, 50])

print(s, "\n")
    # Output :
    # 0    10
    # 1    20
    # 2    30
    # 3    40
    # 4    50
    # dtype: int64


# To create a Series with custom index labels
    # use index=[...]
marks = pd.Series([85, 92, 78], index=["Math", "Physics", "Chemistry"])

print(marks, "\n")
    # Output :
    # Math         85
    # Physics      92
    # Chemistry    78
    # dtype: int64


# To create a Series from a dictionary
    # dictionary keys automatically become the index
scores = pd.Series({"Alice": 90, "Bob": 82, "Charlie": 95})

print(scores, "\n")
    # Output :
    # Alice      90
    # Bob        82
    # Charlie    95
    # dtype: int64


# To inspect Series attributes
    # use .values, .index, .dtype, .shape, .size
s = pd.Series([10, 20, 30], index=["a", "b", "c"])

print("Values :", s.values)
print("Index :", s.index)
print("Dtype :", s.dtype)
print("Shape :", s.shape)
print("Size :", s.size, "\n")
    # Output :
    # Values : [10 20 30]
    # Index : Index(['a', 'b', 'c'], dtype='str')
    # Dtype : int64
    # Shape : (3,)
    # Size : 3


# To access elements from a Series
    # use label indexing or position indexing with .iloc
marks = pd.Series([85, 92, 78], index=["Math", "Physics", "Chemistry"])

print("By label :", marks["Physics"])
print("By position :", marks.iloc[0], "\n")
    # Output :
    # By label : 92
    # By position : 85


# To perform vectorized operations and filtering on a Series
    # apply arithmetic or Boolean conditions directly
s = pd.Series([10, 20, 30, 40, 50])

print(s * 2)
print(s[s > 25], "\n")
    # Output :
    # 0     20
    # 1     40
    # 2     60
    # 3     80
    # 4    100
    # dtype: int64
    # 2    30
    # 3    40
    # 4    50
    # dtype: int64


# To compute summary statistics on a Series
    # use .sum(), .mean(), .max(), .min()
s = pd.Series([10, 20, 30, 40, 50])

print("Sum :", s.sum())
print("Mean :", s.mean())
print("Max :", s.max())
print("Min :", s.min(), "\n")
    # Output :
    # Sum : 150
    # Mean : 30.0
    # Max : 50
    # Min : 10

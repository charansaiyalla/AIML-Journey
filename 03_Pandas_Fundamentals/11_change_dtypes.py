import pandas as pd

df = pd.DataFrame({
    "ID": ["101", "102", "103", "104"],
    "Score": [85, 90, 78, 92],
    "Grade": ["B", "A", "C", "A"],
    "JoinDate": ["2026-01-10", "2026-02-15", "2026-03-20", "2026-04-05"]
})


# To inspect current column data types
    # use .dtypes
print("Original dtypes :\n", df.dtypes, "\n")
    # Output :
    # Original dtypes :
    # ID            str
    # Score       int64
    # Grade         str
    # JoinDate      str
    # dtype: object


# To convert a single column's data type
    # use .astype(new_type)
df["ID"] = df["ID"].astype(int)
df["Score"] = df["Score"].astype(float)

print("After .astype() :\n", df.dtypes, "\n")
    # Output :
    # After .astype() :
    # ID            int64
    # Score       float64
    # Grade           str
    # JoinDate        str
    # dtype: object


# To convert multiple columns at once
    # pass a dictionary to .astype({col: dtype})
df = df.astype({
    "ID": "int32",
    "Grade": "category"
})

print("After multi-column .astype() :\n", df.dtypes, "\n")
    # Output :
    # After multi-column .astype() :
    # ID             int32
    # Score        float64
    # Grade       category
    # JoinDate         str
    # dtype: object


# To convert strings containing invalid numbers safely
    # use pd.to_numeric(..., errors="coerce") → invalid values become NaN
raw = pd.Series(["10", "25", "N/A", "40"])
cleaned = pd.to_numeric(raw, errors="coerce")

print("Safe numeric conversion :\n", cleaned, "\n")
    # Output :
    # Safe numeric conversion :
    # 0    10.0
    # 1    25.0
    # 2     NaN
    # 3    40.0
    # dtype: float64


# To convert date strings into datetime objects
    # use pd.to_datetime()
df["JoinDate"] = pd.to_datetime(df["JoinDate"])

print("JoinDate dtype :", df["JoinDate"].dtype)
print("Join months :", list(df["JoinDate"].dt.month), "\n")
    # Output :
    # JoinDate dtype : datetime64[us]
    # Join months : [1, 2, 3, 4]


# To convert numeric values to string type
    # use .astype(str)
df["ID_str"] = df["ID"].astype(str)

print("ID_str dtype :", df["ID_str"].dtype, "\n")
    # Output : ID_str dtype : str

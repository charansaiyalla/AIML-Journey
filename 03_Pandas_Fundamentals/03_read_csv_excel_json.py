import os
import pandas as pd

# Build temporary file paths inside this script's folder
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(base_dir, "sample_students.csv")
excel_path = os.path.join(base_dir, "sample_students.xlsx")
json_path = os.path.join(base_dir, "sample_students.json")

# Sample dataset used to create CSV, Excel, and JSON files
sample_df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana"],
    "Age": [22, 24, 21, 23],
    "Score": [88, 92, 85, 95]
})


# ============================================================
# 1. CSV FILES
# ============================================================

# To write a DataFrame to a CSV file
    # use .to_csv(path, index=False)
sample_df.to_csv(csv_path, index=False)

# To read a CSV file into a DataFrame
    # use pd.read_csv(path)
df_csv = pd.read_csv(csv_path)

print("From CSV :\n", df_csv, "\n")
    # Output :
    # From CSV :
    #       Name  Age  Score
    # 0    Alice   22     88
    # 1      Bob   24     92
    # 2  Charlie   21     85
    # 3    Diana   23     95


# To read specific columns or limited rows from a CSV
    # use usecols=[...] and nrows=...
df_partial = pd.read_csv(csv_path, usecols=["Name", "Score"], nrows=2)

print("Partial CSV :\n", df_partial, "\n")
    # Output :
    # Partial CSV :
    #     Name  Score
    # 0  Alice     88
    # 1    Bob     92


# ============================================================
# 2. EXCEL FILES
# ============================================================

# To write a DataFrame to an Excel file (requires openpyxl)
    # use .to_excel(path, sheet_name=..., index=False)
sample_df.to_excel(excel_path, sheet_name="Results", index=False)

# To read an Excel file into a DataFrame
    # use pd.read_excel(path, sheet_name=...)
df_excel = pd.read_excel(excel_path, sheet_name="Results")

print("From Excel :\n", df_excel, "\n")
    # Output :
    # From Excel :
    #       Name  Age  Score
    # 0    Alice   22     88
    # 1      Bob   24     92
    # 2  Charlie   21     85
    # 3    Diana   23     95


# ============================================================
# 3. JSON FILES
# ============================================================

# To write a DataFrame to a JSON file
    # use .to_json(path, orient="records", indent=2)
sample_df.to_json(json_path, orient="records", indent=2)

# To read a JSON file into a DataFrame
    # use pd.read_json(path)
df_json = pd.read_json(json_path)

print("From JSON :\n", df_json, "\n")
    # Output :
    # From JSON :
    #       Name  Age  Score
    # 0    Alice   22     88
    # 1      Bob   24     92
    # 2  Charlie   21     85
    # 3    Diana   23     95


# Clean up temporary files created by this demo
for path in (csv_path, excel_path, json_path):
    if os.path.exists(path):
        os.remove(path)

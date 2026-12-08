import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Department": ["AI", "Data", "AI", "ML", "Data"],
    "Age": [22, 25, 23, 27, 24],
    "Score": [88, 92, 79, 95, 84]
})


# To sort rows by a single column (ascending by default)
    # use .sort_values(by="column")
sorted_asc = df.sort_values(by="Score")

print("Sorted by Score (ascending) :\n", sorted_asc, "\n")
    # Output :
    # Sorted by Score (ascending) :
    #       Name Department  Age  Score
    # 2  Charlie         AI   23     79
    # 4      Eve       Data   24     84
    # 0    Alice         AI   22     88
    # 1      Bob       Data   25     92
    # 3    Diana         ML   27     95


# To sort rows in descending order
    # use ascending=False
sorted_desc = df.sort_values(by="Score", ascending=False)

print("Sorted by Score (descending) :\n", sorted_desc, "\n")
    # Output :
    # Sorted by Score (descending) :
    #       Name Department  Age  Score
    # 3    Diana         ML   27     95
    # 1      Bob       Data   25     92
    # 0    Alice         AI   22     88
    # 4      Eve       Data   24     84
    # 2  Charlie         AI   23     79


# To sort by multiple columns with different sort directions
    # pass lists to by=[...] and ascending=[...]
multi_sort = df.sort_values(by=["Department", "Score"], ascending=[True, False])

print("Sorted by Department asc, Score desc :\n", multi_sort, "\n")
    # Output :
    # Sorted by Department asc, Score desc :
    #       Name Department  Age  Score
    # 0    Alice         AI   22     88
    # 2  Charlie         AI   23     79
    # 1      Bob       Data   25     92
    # 4      Eve       Data   24     84
    # 3    Diana         ML   27     95


# To reset row index after sorting
    # use .reset_index(drop=True)
clean_sorted = df.sort_values(by="Score", ascending=False).reset_index(drop=True)

print("Sorted with clean index :\n", clean_sorted, "\n")
    # Output :
    # Sorted with clean index :
    #       Name Department  Age  Score
    # 0    Diana         ML   27     95
    # 1      Bob       Data   25     92
    # 2    Alice         AI   22     88
    # 3      Eve       Data   24     84
    # 4  Charlie         AI   23     79


# To sort by row index labels
    # use .sort_index()
print("Sorted by index descending :\n", df.sort_index(ascending=False), "\n")
    # Output :
    # Sorted by index descending :
    #       Name Department  Age  Score
    # 4      Eve       Data   24     84
    # 3    Diana         ML   27     95
    # 2  Charlie         AI   23     79
    # 1      Bob       Data   25     92
    # 0    Alice         AI   22     88


# To quickly get top N or bottom N rows by a numeric column
    # use .nlargest() and .nsmallest()
print("Top 2 scores :\n", df.nlargest(2, "Score"), "\n")
print("Lowest 2 scores :\n", df.nsmallest(2, "Score"), "\n")
    # Output :
    # Top 2 scores :
    #     Name Department  Age  Score
    # 3  Diana         ML   27     95
    # 1    Bob       Data   25     92
    #
    # Lowest 2 scores :
    #       Name Department  Age  Score
    # 2  Charlie         AI   23     79
    # 4      Eve       Data   24     84

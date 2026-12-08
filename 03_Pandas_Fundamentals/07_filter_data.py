import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Eve"],
    "Department": ["AI", "Data", "AI", "ML", "Data"],
    "Age": [22, 25, 23, 27, 24],
    "Score": [88, 92, 79, 95, 84]
})


# To filter rows using a single condition
    # pass a Boolean condition inside df[...]
high_scorers = df[df["Score"] >= 88]

print("Score >= 88 :\n", high_scorers, "\n")
    # Output :
    # Score >= 88 :
    #     Name Department  Age  Score
    # 0  Alice         AI   22     88
    # 1    Bob       Data   25     92
    # 3  Diana         ML   27     95


# To filter using multiple conditions (AND / OR)
    # wrap each condition in parentheses and use & (and), | (or), ~ (not)
ai_top = df[(df["Department"] == "AI") & (df["Score"] > 80)]

print("AI with Score > 80 :\n", ai_top, "\n")
    # Output :
    # AI with Score > 80 :
    #     Name Department  Age  Score
    # 0  Alice         AI   22     88


# To exclude rows matching a condition
    # use ~ (logical NOT)
not_data = df[~(df["Department"] == "Data")]

print("Not in Data :\n", not_data, "\n")
    # Output :
    # Not in Data :
    #       Name Department  Age  Score
    # 0    Alice         AI   22     88
    # 2  Charlie         AI   23     79
    # 3    Diana         ML   27     95


# To filter rows matching any value in a list
    # use .isin([...])
ai_or_ml = df[df["Department"].isin(["AI", "ML"])]

print("AI or ML :\n", ai_or_ml, "\n")
    # Output :
    # AI or ML :
    #       Name Department  Age  Score
    # 0    Alice         AI   22     88
    # 2  Charlie         AI   23     79
    # 3    Diana         ML   27     95


# To filter rows within an inclusive numeric range
    # use .between(low, high)
mid_age = df[df["Age"].between(23, 26)]

print("Age between 23 and 26 :\n", mid_age, "\n")
    # Output :
    # Age between 23 and 26 :
    #       Name Department  Age  Score
    # 1      Bob       Data   25     92
    # 2  Charlie         AI   23     79
    # 4      Eve       Data   24     84


# To filter text columns using substring matching
    # use .str.contains()
starts_with_a_or_e = df[df["Name"].str.contains("li", case=False)]

print("Name contains 'li' :\n", starts_with_a_or_e, "\n")
    # Output :
    # Name contains 'li' :
    #       Name Department  Age  Score
    # 0    Alice         AI   22     88
    # 2  Charlie         AI   23     79


# To filter using a SQL-like query string
    # use df.query()
queried = df.query("Age >= 24 and Score >= 90")

print("Query result :\n", queried, "\n")
    # Output :
    # Query result :
    #     Name Department  Age  Score
    # 1    Bob       Data   25     92
    # 3  Diana         ML   27     95

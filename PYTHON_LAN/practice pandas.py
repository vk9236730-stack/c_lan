import pandas as pd
import numpy as np
print("\n.....pandas practice.....")
data = {
    "Name"  : ["Vishal", "Rahul", "Priya", "Neha", "Amit"],
    "Maths" : [85, 90, 78, 92, 65],
    "Science": [80, 85, 88, 76, 70],
    "Hindi" : [75, 70, 82, 88, 60]
}
df = pd.DataFrame(data)
print(pd.Series(data))
print(df)
print(df[["Maths", "Science", "Hindi"]].mean())
print(df[["Maths", "Science", "Hindi"]].sum())
print(df[["Maths", "Science", "Hindi"]].max())
print(df[["Maths", "Science", "Hindi"]].min())
print(df[["Maths", "Science", "Hindi"]].mode())
print(df[["Maths", "Science", "Hindi"]].std())








import pandas as pd

# Create
pd.Series()
pd.DataFrame()

# Read
pd.read_csv()
pd.read_excel()
pd.read_json()

# Save
df.to_csv()
df.to_excel()
df.to_json()

# Explore
df.head()
df.tail()
df.shape
df.columns
df.dtypes
df.info()
df.describe()

# Select
df["column"]
df[["col1", "col2"]]
df.loc[]
df.iloc[]

# Clean
df.isna()
df.dropna()
df.fillna()
df.duplicated()
df.drop_duplicates()

# Modify
df["new_column"] = ...
df.drop()
df.rename()
df.astype()
df.replace()

# Filter
df[df["Marks"] > 80]
df.query()
df.isin()
df.between()

# Sort
df.sort_values()
df.sort_index()

# Statistics
df.mean()
df.median()
df.sum()
df.min()
df.max()
df.std()
df.var()
df.count()

# Group
df.groupby()
df.agg()

# Combine
pd.concat()
pd.merge()
df.join()

# Transform
df.apply()
df.map()
df.pivot()
df.pivot_table()
pd.melt()

# Strings
df["Name"].str.upper()
df["Name"].str.lower()
df["Name"].str.contains()

# Dates
pd.to_datetime()
df["Date"].dt.year
df["Date"].dt.month
df["Date"].dt.day

# Useful
df.unique()
df.nunique()
df.value_counts()
df.sample()
df.nlargest()
df.nsmallest()
df.corr()
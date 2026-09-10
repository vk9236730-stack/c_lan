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

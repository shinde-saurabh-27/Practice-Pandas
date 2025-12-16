"""
df.groupby(col_name/[col1,col2,...])["target_col_name"].sum/mean()
"""

import pandas as pd

data = {
    "name":['ram',"tatya", 'shyam', 'ghanshyam', 'sundar', 'jetha','babita'],
    "age":[33,34,33,None,5,4,34],
    "income":[334342,None,23235,6654,None,74,7744]
}

df = pd.DataFrame(data)

df.interpolate(method="linear", inplace=True)

grp_df = df.groupby(["age","name"])["income"].sum()
print(grp_df)
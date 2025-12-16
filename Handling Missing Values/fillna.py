#fillna(value, inplace=True) - fills the null values by given value

import pandas as pd

data = {
    "name":['ram',None, 'shyam', 'ghanshyam', 'sundar', 'jetha','babita'],
    "age":[33,35,65,None,5,4,34],
    "income":[334342,None,23235,6654,None,74,7744]
}

df = pd.DataFrame(data)

#filling by default value
# df.fillna(0, inplace=True)

#filling by mean/median value
df['age'].fillna(df["age"].median(), inplace=True)
df['income'].fillna(df['income'].mean(), inplace=True)
print(df)
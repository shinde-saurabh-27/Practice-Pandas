#df.sort_values(by="column_name", ascending=True/False, inplace=True)
#for multiple columns
#df.sort_values(by=["col1", "col2"], ascending=[T/f,T/f], inplace=True)

import pandas as pd

data = {
    "name":['ram',None, 'shyam', 'ghanshyam', 'sundar', 'jetha','babita'],
    "age":[33,35,65,None,5,4,34],
    "income":[334342,None,23235,6654,None,74,7744]
}

df = pd.DataFrame(data)
df.interpolate(method="linear", inplace=True)
#single column
# df.sort_values(by="income", ascending=True, inplace=True)
#multiple column
df.sort_values(by=["age", "income"], ascending=[True, True], inplace=True)
print(df)
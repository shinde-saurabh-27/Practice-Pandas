#df.interpolate(method="", axis=0/1, inplace=True/False)

import pandas as pd

data = {
    "name":['ram',None, 'shyam', 'ghanshyam', 'sundar', 'jetha','babita'],
    "age":[33,35,65,None,5,4,34],
    "income":[334342,None,23235,6654,None,74,7744]
}

df = pd.DataFrame(data)

df.interpolate(method="linear", inplace=True)
print(df)
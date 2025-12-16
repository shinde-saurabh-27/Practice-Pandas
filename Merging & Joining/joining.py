#concatenating two or more dataframes

#pd.concat([df1,df2,...], axis=0/1, ignore_index=T/F)
#axis 0 -> rowwise/vertical concatenation
#axis 1 -> columnwise/horizontal concatenation

import pandas as pd

df1 = pd.DataFrame({
    "ID":[1,2],
    "name":['suresh','ramesh']
})

df2 = pd.DataFrame({
    "ID":[3,4],
    "name":["ram","shyam"]
})

joint_df = pd.concat([df1, df2], axis=0, ignore_index=True)
print(joint_df)
#pd.merge(df1, df2, on="common_col_name", how="inner/outer/left/right/cross")

import pandas as pd

data1 = {
    'CostumerID':[1,2,3],
    'Name':['suresh','kalpesh','ramesh']
}

data2 = {
    'CostumerID':[1,2,4],
    'Name':['rahul', 'rohit', 'rushi']
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

# merged_df_inner = pd.merge(df1, df2, on="CostumerID", how="inner")
# merged_df_outer = pd.merge(df1, df2, on="CostumerID", how="outer")
# merged_df_left = pd.merge(df1, df2, on="CostumerID", how="left")
# merged_df_right = pd.merge(df1, df2, on="CostumerID", how="right")
# merged_df_cross = pd.merge(df1, df2, how="cross")
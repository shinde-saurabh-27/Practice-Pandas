import pandas as pd

data = {
    "name":['ram',None, 'shyam', 'ghanshyam', 'sundar', 'jetha','babita'],
    "age":[33,35,65,None,5,4,34],
    "income":[334342,None,23235,6654,None,74,7744]
}

df = pd.DataFrame(data)

#checking for null values - returns boolean df
is_null_df = df.isnull()

#null values per column
null_per_column = df.isnull().sum()

#total null values in entire dataframe
total_null_count = df.isnull().sum().sum()
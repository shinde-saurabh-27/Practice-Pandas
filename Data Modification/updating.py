#updating values in dataset

#syntax: df.loc[row_index, column_name] = new_value

import pandas as pd

df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")

df.loc[4, "age"] = 34
print(df.head())


#updating the entire column - reasign the updated value to the targeted column itself
df["age"] = df["age"] + 34
print(df.head())
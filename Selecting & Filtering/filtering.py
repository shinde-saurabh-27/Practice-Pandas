import pandas as pd

df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")

#filtering a row using single condition
filtered_rows = df[df["age"] > 22]

#filtering rows using multiple conditions
filtered_rows_mc = df[(df["age"] > 22) & (df["gender"] == "male")]
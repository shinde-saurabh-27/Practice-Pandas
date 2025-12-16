#syntax: df.drop(columns=["col1", "col2"], inplace=True)

import pandas as pd

df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")

print(df.info())

df.drop(columns=["study_method", "sleep_hours"], inplace=True)
print(df.info())
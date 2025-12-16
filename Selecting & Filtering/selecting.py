import pandas as pd

df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")

columns = df.columns

#selection a perticular column using its name
column_gender = df["gender"]

#selecting multiple columns
columns_gender_age = df[["gender", "age"]]
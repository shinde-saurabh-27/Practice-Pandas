import pandas as pd

df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")

#shape - returns no of rows x no of columns
shape = df.shape

#columns - returns names of all the columns
col = df.columns

#see first rows - default(5)
first_rows = df.head(10)

#see last rows - default(5)
last_rows = df.tail(10)

#all information about dataframe
information = df.info()

#description about dataframe
desc = df.describe()
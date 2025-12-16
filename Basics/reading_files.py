#importing packages
import pandas as pd

#loading excel
dfe = pd.read_excel("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\random_data.xlsx")

#loading csv
df = pd.read_csv("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\Exam_Score_Prediction.csv")


"""
if the issue is in the reading files and says can not decode 
just use pd.read_csv("path", encoding="utf-8")
    or   pd.read_csv("path", encoding="latin1")
"""
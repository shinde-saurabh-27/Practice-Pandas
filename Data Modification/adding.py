import pandas as pd

df = pd.read_excel("C:\\Users\\SAURABH\\Desktop\\Python\\PandasBolte\\Datasets\\random_data.xlsx")

print("Original dataset")
print(df)

#direct method
df["nickname"] = ['sonya','monya','babli','pintya']
print("after adding data")
print(df)

df["Bonus"] = df["salary"] * 1.05
print(df)

#using insert() method
#syntax: df.insert(loc, column_name, column_data)
df.insert(1, "isAdult", [x>23 for x in df["age"]])
print(df)
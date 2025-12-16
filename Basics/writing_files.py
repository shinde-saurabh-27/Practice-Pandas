import pandas as pd

data = {
    "Name":['karan','arjun','saurabh','akash'],
    "Age":[34, 12, 32, 22],
    "Salary":[3433434,34335465,5776,85565]
}

df = pd.DataFrame(data)

#to csv
# df.to_csv("path", index=False)

#to excel
# df.to_excel("path")

#to json
# df.to_json("path")
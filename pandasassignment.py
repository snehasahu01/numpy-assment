# assignment 1
#question 1
# import pandas as pd
# series = pd.Series([10,20,30,40,50])
# print(series)

#question 2
# import pandas as pd
# series = pd.Series(["Aman","Rahul","Neha","Priya"])
# print(series)

#question 3 
# import pandas as pd
# series = pd.Series({
#     "Math": 80,
#     "science":75,
#     "english":90
# })
# print(series)

#question 4 
# import pandas as pd
# Name = pd.Series(["Aman","Rahul","Neha"])
# Age = pd.Series([21,22,20])
# df = pd.DataFrame({
#     "Name" : Name,
#     "Age": Age,
# })
# print(df)

#question 5 
# import pandas as pd 
# Employee = pd.Series(["john","sara","mike"])
# Salare = pd.Series([50000,60000,55000])
# df = pd.DataFrame({
#     "Employee": Employee,
#     "Salare": Salare,
# }) 
# print(df)

#question 6 
# import pandas as pd
# import numpy as np
# array = np.array([[1,2],[3,4],[5,6]])
# df = pd.DataFrame(array)
# print(df)

#question 7 
# import pandas as pd
# Prodect = pd.Series(["lapto","musice","keybord"])
# price = pd.Series([50000,500,1200])
# df = pd.DataFrame({
#     "Prodect": Prodect,
#     "price": price,
# })
# print(df)

#question 8 
# import pandas as pd
# df = pd.DataFrame({
#     "name": ["aman","rahul","neha"],
#     "age": [12,15,20]
# })
# df.info()

#question 9
# import pandas as pd
# Name = pd.Series(["A","B","C"])
# Marck = pd.Series([80,75,90])
# df = pd.DataFrame({
#     "Name": Name,
#     "Marck": Marck,
# })
# print(df)

#assiment 2 & 3
#question 1
# import pandas as pd
# name = pd.Series(["aman","rahul","neha","priya","ravi"])
# age = pd.Series([21,22,20,23,24])
# df = pd.DataFrame({
#     "name" : name,
#     "age" : age,
# })
# print(df.head(3))

#question 2 
# import pandas as pd
# df = pd.DataFrame({
#     "student" : ["aman","rahul","ayush","keldeep","niharika"],
#     "age" : [32,23,54,21,22],
# })
# print(df.tail(2))

#question 3 
# import pandas as pd 
# df = pd.DataFrame({
#     "name": ["Aman","Rahul","Neha"],
#     "marks" : [85,64,95],
# })
# print(df.info())

#question 4
# import pandas as pd
# df = pd.DataFrame({
#     "name" : ["Aman","neha","priya"],
#     "age" : [23,13,24],
#     "city" : ["bhopal","bhopal","bhopal"],
# })
# print(df.shape)
# print(df.dtypes)

#question 5
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman","priya","Neha"],
#     "Age": [21,22,34],
#     "City": ["bhopal","mumbai","jaipur"],
# })
# print(df.loc[0,["Name","City"]])

#question 6
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman","Rahul","Neha","Priya"],
#     "Age": [21,43,12,32],
#     "City": ["bhopal","Delhi","Mumbai","Indore"],
# })
# print(df.iloc[1, :2])

#question 7
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman","Rahul","Neha","Priya"],
#      "Marks": [89,90,34,38]
# })
# print(df.rename(columns={"Marks":"Score"}))
# print(df)

#question 8
# import pandas as pd
# df = pd.DataFrame({
#     'Name':["Aman",None,"priya"],
#     "Marks":[39,89,None]
# })
# df = df.fillna({
#     "Name": "unknow",
#     "Marks":0
# })
# print(df)

#question 9
# import pandas as pd
# df = pd.DataFrame({
#     "City" : ["BPL","IND","BPL"],
# })
# df["City"] = df["City"].replace({
#     "BPL": "Bhopal",
#     "IND" : "Indore",
# })
# print(df)

#question 10
# import pandas as pd
# df = pd.DataFrame({
#     "Name" : ["Aman","Rahul","Aman","Neha"],
# })
# print(df.duplicated())
# print(df.drop_duplicates())

#assiment 4
#question 1 
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Riya",None],
#     "Age":[21,None,25]
# })
# print(df.isnull())

#question 2 
# import pandas as pd 
# df = pd.DataFrame({
#     "Name":["Aman",None,"Raj"],
#     "Age":[20,None,25]
# })
# print(df.isnull().sum())

#question 3
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj"],
#     "Age":[20,None],
# })
# df["Age"] = df["Age"].fillna(0)
# print(df)

#question 4
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj"],
#     "City" :["Bhopal",None],
# })
# df = df.fillna({
#     "Name": "Name",
#      "City":"unknow"
# })
# print(df)

#question 5 
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj",None],
#     "Age":[20,25,30]
# })
# df = df.dropna()
# print(df)

#question 6 
# import pandas as pd
# df = pd.DataFrame({"Age":[20,25,30]})
# print(df["Age"].astype(float))

#question 7 
# import pandas as pd
# df = pd.DataFrame({
#     "City":["Delhi","Mumbai","Delhi"]
# })
# df["City"] = df["City"].replace("Delhi","New Delhi")
# print(df["City"])

#question 8 
# import pandas as pd
# df = pd.DataFrame({
#     "Score":[88,90,88,75]
# })
# df["Score"] = df["Score"].replace(88,100)
# print(df)

#question 9
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj"],
#     "City":["Bhopal","Indore"]
# })
# print(df["City"])

#question 10
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj","Riya"]
# })
# df = df.drop(1)
# print(df)

#question 11
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj","Aman"]
# })
# print(df.duplicated())

#question 12
# import pandas as pd
# df = pd.DataFrame({
#     "Name":["Aman","Raj","Aman"]
# })
# print(df.drop_duplicates())

#question 13 
# import pandas as pd
# data = {
#     "Name":["Aman","Raj","Aman",None],
#     "Age":[20,None,20,25],
#     "City":["Bhopal","Delhi","Bhopal","Indore"]
# }
# df = pd.DataFrame(data)
# df["Age"] = df["Age"].fillna(df["Age"].mean())
# df = df.drop_duplicates()
# print(df)

#assingment 5
#question 1
# import numpy as np
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(array)

#question 2
# import numpy as np 
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(array*2)

#question 3
# import numpy as np 
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(np.sum(array,axis=1))

#question 4
# import numpy as np 
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(np.sum(array,axis=0))

#question 5
# import numpy as np 
# array = np.array([[1,2,3],[4,5,6],[7,8,9]])     
# print(array[1])

#question 6 
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df) 

#question 7 
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# df["BOnus"] = df["Marks"] + 5
# print(df)

#question 8 
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df[df["Marks"] > 80])

#question 9 
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df.iloc[0])

#question 10
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df.iloc[2])

#question 11
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df.iloc[0:2])

#question 12
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# print(df.iloc[:,0])

#question 13
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# df.loc[df["Name"]=="Amit","Marks"] = 75
# print(df)

#question 14
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Raj","Amit","Neha","Priya"],
#     "Marks": [80,70,90,85]
# })
# df = df.sort_values(by="Marks",ascending=False)
# print(df)

#assignment 6 
#question 1 
# import pandas as pd
# df = pd.DataFrame({
#     "Age": [25,18,30,22],
# })
# df = df.sort_values(by="Age")
# print(df)

#question 2 
# import pandas as pd 
# df = pd.DataFrame({
#     "Marks": [70,95,80,60],
# })
# df = df.sort_values(by="Marks",ascending=False).reset_index(drop=True)
# print(df)

#question 3 
# import pandas as pd
# df = pd.DataFrame({
#     "Age": [20,25,30,25]
# })
# print(df['Age'].mean())

#question 4 
# import pandas as pd 
# df = pd.DataFrame({
#     "Marks":[50,60,70,80,90]
# })
# print(df["Marks"].median())

#question 5
# import pandas as pd
# df = pd.DataFrame({
#     "Age": [20,25,25,30,25]
# })
# print(df['Age'].mode())

#question 6 
# import pandas as pd
# df = pd.DataFrame({
#     "Score":[78,90,68,88]
# })
# print(df["Score"].max())

#qquestion 7
# import pandas as pd 
# df = pd.DataFrame({
#     "Score": [70,90,68,88],
# })
# print(df["Score"].min())

#question 8 
# import pandas as pd
# df = pd.DataFrame({
#     "City":["bhopal","indore","bhopal","jabalpur"]
# })
# print(df["City"].value_counts())

#question 9 
# import pandas as pd
# df = pd.DataFrame({
#     "City":["A","A","B","C"]
# })
# percentage = df["City"].value_counts(normalize=True)*100
# for City,percent in percentage.items():
#     print(f"{City} = {percent:.0f}%")

#question 10
# import pandas as pd
# df = pd.DataFrame({
#     "Name":['Aman','Raj','Riya'],
#     "salary":[30000,50000,40000]
# })
# df = df.sort_values(by="salary",ascending=False)
# print(df["Name"])

#question 11
# import pandas as pd 
# df = pd.DataFrame({
#     "Math":[10,20,30,40],
#     "science":[15,25,35,45]
# })
# print(df["Math"].corr(df["science"]))

#question 12
# import pandas as pd 
# df = pd.DataFrame({
#     "Math":[10,20,30,40],
#     "science":[15,25,35,45]
# })
# print(df["Math"].cov(df["science"]))

#question 13 
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman", "Raj", "Riya", "Neha"],
#     "City": ["Bhopal", "Indore", "Bhopal", "Indore"],
#     "Age": [22, 20, 21, 19]
# })
# df = df.sort_values(by=["City", "Age"])
# print(df)

#question 14
# import pandas as pd
# df = pd.DataFrame({
#     "Marks":[60,70,80,90]
# })
# print(df["Marks"].mean())
# print(df["Marks"].median())
# print(df["Marks"].max())
# print(df["Marks"].min())

#question 15
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman", "Raj", "Riya", "Neha"],
#     "Age": [22, 20, 21, 19],
#     "Score": [85,92,78,95],
#     "Heigh":[170,175,165,168]
# })
# print(df.sort_values(by="Score",ascending=False))
# print(df["Age"].mean())
# print(df["Heigh"].median())
# print(df["Score"].value_counts())

#assignment 7
# question 1 
# import pandas as pd
# df = pd.DataFrame({
#     "City": ["bhopal","indore","bhopal","delhi"]
# })
# print(df["City"].unique())

#question 2
# import pandas as pd
# df = pd.DataFrame({
#     "City": ["bhopal","indore","bhopal","delhi"]
# })
# print(df["City"].nunique())

#question 3 
# import pandas as pd
# df = pd.DataFrame({
#     "City": ["bhopal","indore","bhopal","delhi"]
# })
# print(df["City"].value_counts())

#question 4
# import pandas as pd
# df = pd.DataFrame({
#     "City": ["bhopal","bhopal","delhi"],
#     "Marks":[80,90,70]
# })
# result = df.groupby("City")["Marks"].mean()
# print(result)

#question 5 
# import pandas as pd
# df = pd.DataFrame({
#     "student":["Aman","Raj","Riya"],
#     "Marks":[80,90,70]
# })
# df = df.sort_values(by="Marks")
# print(df)

#question 6 
# import pandas as pd
# df = pd.DataFrame({
#     "student":["Aman","Raj","Riya"],
#     "Marks":[80,90,70]
# })
# df = df.sort_values(by="Marks",ascending=False)
# print(df)

#question 7
# import pandas as pd 
# df = pd.DataFrame({
#     "student":["Aman","Raj","Riya"],
#     "Marks":[80,90,70]
# })
# print(df[df["Marks"] > 75])

#question 8 
# import pandas as pd 
# df = pd.DataFrame({
#     "student":["Aman","Raj","Riya"],
#     "Age":[20,22,21],
#     "Marks":[80,90,70]
# })
# print(df[(df["Marks"] > 70) & (df["Age"] > 20 )])

#question 9 
# import pandas as pd 
# df = pd.DataFrame({
#     "Employee" :["Aman","Raj","Riya"],
#     "Department":["HR","IT","It"],
#     "Salary":[50000,60000,60000]
# })
# result = df.groupby("Department")["Salary"].sum()
# print(result)

#question 10
# import pandas as pd
# df = pd.DataFrame({
#     "Name": ["Aman", "Rahul", "Neha", "Priya", "Riya"],
#     "Age": [21, 22, 20, 23, 21],
#     "City": ["Bhopal", "Indore", "Bhopal", "Delhi", "Indore"],
#     "Marks": [85, 70, 95, 80, 90]
# })
# print(df["City"].unique())
# print(df["City"].value_counts())
# print(df[df["Marks"] > 80])
# print(df.sort_values(by="Marks"))
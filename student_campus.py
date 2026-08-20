import pandas as pd
df = pd.read_csv("Presentation/sample_student_marks.csv")

print("First 5 rows (df.head())")

print(df.head())

print("\n Summary Info (df.info())")

print(df.info())

print("\nDescriptive Statistics (df.describe())")

print(df.describe())

print("\n Last 5 rows (df.tail())")

print(df.tail())

print("\n Shape of DataFrame (df.shape)")

print(df.shape)

df["Gender"] = "Female"

df["House"] = "Red"

df["Club"] = "Science"

print("\nStudent Name Column")

print(df["Name"])

print("\nName Gender and House")

print(df[["Name", "Gender", "House"]])

print("\nClub Value at Index Label 0")

print(df.loc[0, "Club"])

print("\nValue at 3rd Row and 2nd Column")

print(df.iloc[2, 1])


print("\nDetails of 5th Student")

print(df.iloc[4])

print("\nFirst 10 Records")

print(df.head(10))

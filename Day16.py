import pandas as pd
url = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-Arya/main/student-data.json"
df = pd.read_json(url)
# by default ascending is true
# inplace change the original dataframe
# by default orginal dataframe is not changed
df.sort_values(by="english", ascending=False, inplace=True)
# print(df)
# add new column total
df["total"] = df["english"] + df["english"] + df["maths"]
#print(df)
# add row
df.loc[14] = ["abc", 'Male', 50, 80, 80, 210]
df
#delete row
df.drop(14, inplace=True)
df
# delete column
df.drop("total", axis=1, inplace=True)
df['doj'] = ["2020-01-01", "2020-02-01", "2020-03-01", "2020-04-01", "2020-05-01", "2020-06-01", "2020-07-01", "2020-08-01", "2020-09-01", "2020-10-01", "2020-11-01", "2020-12-01", "2021-01-01", "2021-02-01"]
print(df)
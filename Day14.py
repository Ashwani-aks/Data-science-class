# pd.series
import pandas as pd
# list
l = [1,2,3,4,5]
# create a pandas series
s = pd.Series(l)
print(s)

#
d = {
    "name":["dheeraj","kunal","praveen","anjali","abhishek singh"],
    "rollno":[20,21,22,23,24]
}
df = pd.DataFrame(data=d)
print(df)
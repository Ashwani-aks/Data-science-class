import pandas as pd
# list



# dictionary
dict = {"name":["dheeraj","kunal","praveen","anjali","abhishek singh"],
        "age":[20,21,22,23,30],
        "salary":[15000,20000,25000,30000,35000]
        }
df = pd.DataFrame(dict)
print(df)


#import
# read_csv(file name)
# read_excel(file name)
# read_json(file name)

#export
# to_csv(file name)
# to_excel(file name)
# to_json(file name)

#csv
df = pd.read_csv('file1.csv', header=None)
print(df)

#json
df = pd.read_json('file3.json', orient='records')
print(df)

#excel
df = pd.read_excel('file2.xlsx')
print(df)
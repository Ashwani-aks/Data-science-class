# data split training testing
import csv
import urllib.request
from sklearn.model_selection import train_test_split
 
data = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-Arya/main/extended_salary_data.csv"
 
df = pd.read_csv(data)
# print(df)
 
# split data
X = df['experience'] # capital X
y = df['salary']
 
# train test split
x_train,x_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
print("x train: ",x_train )
print("x test: ",x_test)
print("y train: ", y_train)
print("y test: ", y_test)
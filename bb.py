#Project
import pandas as pd
url="https://raw.githubusercontent.com/Anu4477/Data-science/main/temperature_data.json"
df=pd.read_json(url)
df
 
#TASK 1->row 3
df=df.drop(2)
df
 
#Task 2 ->meamn of humidity
df['humidity_pct']=df['humidity_pct'].fillna(df['humidity_pct'].mean())
df
 
#task 3->new column ->farenheit |
df['temprature_f']=(df['temperature_c']*1.8 + 32)
df
 
#task 4-subplots ->pie
import matplotlib.pyplot as plt
 
fig, aux = plt.subplots(1, 2, figsize=(10, 5))
 
# Pie chart 1: Temperature
aux[0].pie(df['temperature_c'], labels=df['day'], autopct='%1.1f%%')
aux[0].set_title('Temprature Distribution')
 
# Pie chart 2: Humidity
aux[1].pie(df['humidity_pct'], labels=df['day'], autopct='%1.1f%%')
aux[1].set_title('Humidity Distribution')
 
plt.tight_layout()
 
#save image
plt.savefig('pie.jpg')
plt.show()
 
# subplots 2d
import matplotlib.pyplot as plt
# graph 1
year = [2010,2015,2020,2025]
dairy = [100,520,630,400]
 
# graph 2
farming = [300,200,250,100]
 
# graph 3
college = [10,20,25,30]
 
# graph 4
transport = [50,75,100,150]
 
 
fig,aux = plt.subplots(2,2) # 4 cols
# first row and first cols
aux[0][0].plot(year,dairy)
aux[0][0].set_xlabel("year")
aux[0][0].set_ylabel("dairy")
aux[0][0].set_title("dairy production")
 
aux[0][1].bar(year,farming)
aux[0][1].set_xlabel("year")
aux[0][1].set_ylabel("farming")
aux[0][1].set_title("farming production")
 
aux[1][0].pie(year,labels=college)
aux[1][0].set_xlabel("year")
aux[1][0].set_ylabel("college")
aux[1][0].set_title("college production")
 
aux[1][1].scatter(year,transport)
aux[1][1].set_xlabel("year")
aux[1][1].set_ylabel("transport")
aux[1][1].set_title("transport production")
 
plt.tight_layout()
 
plt.savefig("subplot.jpg")

plt.show()

# -------------Assignment--------------------
import pandas as pd

url = "https://raw.githubusercontent.com/rajendra0968jangid/Ds-arya/main/temperature_data.json"
df = pd.read_json(url)
 
# drop row 3 -> day = wednesday
df.dropna(subset=["temperature_c"],inplace=True)
df
 
# fill average value -> humidity -> nan
df.fillna(df['humidity_pct'].mean(),inplace=True)
df
 
# new cols -> farenheit   | cell*1.8 -> + 32
df['temperature_f'] = (df['temperature_c'] * 1.8)+32
df
# subplots -> 1d -> line chart | pie chart
fig,aux = plt.subplots(1,2)
aux[0].plot(df["humidity_pct"],df["temperature_c"])
aux[0].set_xlabel("humidity")
aux[0].set_ylabel("temperature in celsius")
aux[0].set_title("humidity with celsius")
 
aux[1].pie(df["temperature_f"],labels=df["day"],autopct="%1.1f%%")
aux[1].set_title("humidity with farenheit")
# save image data
plt.savefig("project1.pdf")
plt.show()
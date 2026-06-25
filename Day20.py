import numpy as np
import matplotlib.pyplot as plt

# ----------------histogram chart----------------
marks = [40, 55, 60, 70, 75, 90, 33, 50]
plt.hist(marks,bins=2)
plt.show()


#-----------------pie chart-----------------------
fruits = ["apple", "bannana", "orange", "watermelon"]
count = [40, 30, 15, 70]
plt.pie(count, labels=fruits)
plt.show()

# percentage
fruits = ['apple','banana','orange','watermelon']
count = [40,30,15,70]
colors = ['red','yellow','orange','green']
plt.pie(count, labels = fruits,colors=colors, startangle = 90, autopct="%1.1f%%")
plt.show()


#--------------subplot------------

# first chart
x = [1,2,3,4,5]
y = [10,20,30,40,55]
 
plt.subplot(1,2,1) # row,cols,position
plt.plot(x,y)
plt.xlabel("x axis")
plt.ylabel("y axis")
 
# second chart
x1 = ['apple','banana','orange','watermelon']
y1 = [40,30,15,70]
 
plt.subplot(1,2,2) # row,cols, position
plt.pie(y1,labels=x1,startangle=90)
plt.xlabel("x1 axis")
plt.ylabel("y1 axis")
plt.tight_layout()
plt.show()
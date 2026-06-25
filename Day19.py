import matplotlib.pyplot as plt
import numpy as np

#------------------line graph------------------
x = [2010, 2015, 2020, 2025, 2030] # x cord
y1 = [100, 200, 250, 100, 50] 
y2 = [150, 250, 300, 250, 200] # y cord
y3 = [200, 300, 350, 400, 450] # y cord

plt.figure(figsize=(6,5)) #figure size      # (width, height)
plt.plot(x,y1, label="Product A", marker="o", color="blue", linewidth=2, linestyle="-") #line graph
plt.plot(x,y2, label="Product B", marker="s", color="red", linewidth=2, linestyle=":") 
plt.plot(x,y3, label="Product C", marker="^", color="green", linewidth=2, linestyle="--") 

plt.xlabel("Year")
plt.ylabel("Sales")
plt.title("Sales report")
plt.legend() # info about label
plt.show()


#------------------bar graph------------------
x = ["Group A", "Group B", "Group C", "Group D"] # x cord
y1 = [10, 20, 20, 40]
plt.bar(x,y1)
plt.show()

# ------------------multi bar graph------------------
x= np.array([1, 2, 3, 4]) # x cord        numpy
y1 = [10, 20, 20, 40] 
y2 = [20, 30, 25, 30] # y cord

w = 0.40
plt.bar(x-w/2, y1, width=w, label="Boys")# bottom = y1
plt.bar(x+w/2, y2, width=w, label="Girls")

plt.xlabel("Groups")
plt.ylabel("No of students")
plt.title("Students in each group")
plt.legend()
plt.show()


# 3 graph
x= np.array([1, 2, 3, 4]) # x cord
y1 = [10, 20, 20, 40] 
y2 = [20, 30, 25, 30] # y cord
y3 = [30, 40, 35, 20]

w = 0.90
plt.bar(x-w/3, y1, width=w/3, label="Boys")# bottom = y1
plt.bar(x, y2, width=w/3, label="Girls")
plt.bar(x+w/3, y3, width=w/3, label="Others")

plt.xlabel("Groups")
plt.ylabel("No of students")
plt.title("Students in each group")
plt.legend()
plt.show()
 

# 4 graph
groups = ["A", "B", "C", "D"]
 
A = [10,20,15,25]
B = [15,25,20,30]
C = [5,8,6,10]
D = [12,18,14,22]
 
x = np.arange(len(groups))
w = 0.2
 
plt.bar(x-1.5*w, A, width=w, label="A")
plt.bar(x-0.5*w, B, width=w, label="B")
plt.bar(x+0.5*w, C, width=w, label="C")
plt.bar(x+1.5*w, D, width=w, label="D")
 
plt.xticks(x, groups)
 
plt.xlabel("Groups")
plt.ylabel("Values")
plt.title("4 Bar Comparison")
 
plt.legend()
plt.show()
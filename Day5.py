# nested dictionary


# nested list
l = [10,20,30,["hello","hello1","hello2",[True,False]]]
for i in range(len(l)):
    if type(l[i]) == list:
        for j in range(len(l[i])):
            if type(l[i][j]) == list:
                for k in range(len(l[i][j])):
                    print(l[i][j][k])
                else:
                    print(l[i][j])
            else:
                print(l[i][j])
    else:
        print(l[i])


print(l[3][1:3])



# map
l = [10,20,30,40,50]
def square(x):
    return x*x

s = list(map(square,l))
print(s) 


# filter
def helo(x):
  return x.endswith("a")

l = ["apple","bannana","cat","dog"]
L1 = list(filter(helo,l))
print(L1)

#alternative of filter
L2 = []
for i in l:
    if 'a' == i[-1]:
        L2.append(i)
print(L2)



#error handling

# try


# try and except
try:
    n1=10
    n2=5
    print(n1/n2)
except:
    print("error")

#try except finally
try:
    n1=10
    n2=0
    print(n1/n2)
except:
    print("error")
finally:
    print("hello finally divided")
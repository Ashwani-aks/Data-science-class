# [] --empty list -- false
# {} --empty dictionary -- false
# () --empty tuple -- false
# 0 -- false   
# 0.0 -- false
# None -- false
# [1,2,3,4,5] -- non empty list -- true
# {"key": "value"} -- non empty dictionary -- true


# server monitoring boolean example 
server_down = True
backup_active = False
if server_down and not backup_active:
    print ("Alert: Server is down and backup is not active!")


# bitwise operator -- & | ^ ~ << >>
a=5
b=2
print (a & b) 
print (a | b) 
print (22 >> 1) # print (22 // 2) same answer
print (22 >> 2) # print (22 // 4) same answer 
print (22 << 1) # print (22 * 2) same answer 
print (22 << 2) # print (22 * 4) same answer


# identity operator -- is and is not
# -5 to 256 -- all integer in this range use same memory address
n=-5
n1=-5
print (n == n1) # value
print (n is n1) # value and address
print (id(n), id(n1))

n=256
n1=256
print (n == n1) 
print (n is n1) 
print (id(n), id(n1))

n=-6
n1=-6
print (n == n1) 
print (n is n1) 
print (id(n), id(n1))

n=[1,2,3]
n1=[1,2,3]
print (n == n1) 
print (n is n1) 
print (id(n),"\n", id(n1))



# conditianal statement -- if elif else
b=10
c=20
if b > c:
    print ("b is greater than c")

# loop -- for and whiledww
b=[1,2,3,4,5,6,7,8,9,10]
i=0
while i < len(b):
    print (b[i])
    i+=1

l = [10,[11,12,13,14]]
for i in range(len(l[1])):
    print(l[1][i])

for i in l[1]:
    print (i)
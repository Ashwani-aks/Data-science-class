a = 1000
print (a)
print (id(a))
print (type(a))


c = input("Enter a number:")
print(c)
print(type(c))
# PRINT(c+10)     type diffrent
print (c + str(10))
print (int(c) + 10)
# type seme
# below line not give error
print (c * 10)


# operands 
# + - * % ** //
# arthenatic operator are binary 
# unary -- work on two 

# ternary -- work on three there are no ternary in python

b = 10
print (a / b)
print (a // b) # float division -- give int answer

# \ -- used for next line

num1= int(input("Enter a number 1: "))
num2 = 2
print (num1 / num2)

# relational operator -- gives answer in boolean (true or false)
# >  <  >=  <=  ==  !=

# assignment operator
# =  +=  -=  *=  /=  %=  **=  //= 

# logical operator -- and or not
# -ve +ve no -- true
# 0 -- false
# empty string   ""-- false
# non empty string   "hello"-- true
# space "  " -- true 
# empty list -- false
a=10
b=20
print (a and b) # if a is true then b is answer otherwise a is answer
print (a or b) # if a is true then a is answer otherwise b is answer
print (not a) # if a is true then false otherwise true

a="Alice"
b=""
print (a and b) 
print (a or b) 
print (not a) 

# identity operator -- is and is not

# bitwise operator -- & | ^ ~ << >> 
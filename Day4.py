# FUNCTIONS -- declered by using the "def" keyword
# arguments -- values passed to a function when calling it
# parameters -- variables used in the function definition to receive the arguments
def greet(name):
    print(f"Hello, {name}!")
greet("me")

def add(a=0,b=0):
    print(a+b)
add(5,10)
add()

# one parameer but many arguments
def std(*a):
    print(a)
    print(type(a))
std(1,2,3,4,5)
std("a","b","c")

def std(a,b):
    return a+b

std(1,2)
std(1,2,3,4,5,6) # error -- too many arguments
# call the latrest defined function -- std(a,b) in this case

def marks(a):
    for i in range(len(a)):
        print(a[i])
marks([1,2,3,4,5])

def address(a):
    for i in a:
        for j in i:
            print(j)
address(["hello","world"])


# lambda function -- anonymous function -- function without a name -- single line function -- used for small operations -- syntax -- lambda arguments: expression
# syntax -- lambda arguments: expression
add = lambda a,b: a+b
print(add(5,10))

a = lambda *x: x
print(a(1,2,3,4,5))
# loop k lia bracket ka use karna padta hai
a = lambda *x: [i for i in x]
print (a(10,20,30))


# list comprehension -- use for loop in one line
print([i for i in range(10)])

l=[1,2,3,4,5]
print([l[i] for i in range(len(l))]) 


#list -- indexing and slicing
l=[1,2,3,4,5]
print(l[0])  # indexing
print(l[1:4])  # slicing

# list methods -- append, extend, insert, remove, pop, clear, index, count, sort, reverse
l.append(6)
l.insert(1,100)

#dictionary -- key value pair 
d={"name":"Alice", "age":30, "city":"New York"}
print(d["name"])
print(d.keys())
print(d.values())
for i in d.keys():
    print (i)

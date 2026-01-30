# ***********FUNCTIONS**********
# block of code performs specific task when it get called
# 1.BUILD-IN FUNCTION->already in python
# 2.User defined function ->defined by user for convineance 

def geo_mean(a,b): # We created a function which calculates the geomatric of two numbers
    mean=(a*b)/(a+b)
    return mean # return statement return the value if not return anything then return NONE

print("Geomatric mean of 2 and 3:",geo_mean(2,3)) # here we are calling the function
print("Geomatric mean of 100 and 300:",geo_mean(100,300))
print("Geomatric mean of 212 and 301:",geo_mean(212,301))


def w_greater(a,b): # created a function shows which is greater
    if a>b:
        print(a,"is greater than",b)
    elif a==b:
        print(a,"is equal to",b)
    else:
        print(b,"is greater than",a)
        
w_greater(2,3) # these are the positional arguments means a=2,b=3
w_greater(-1,-7)
w_greater(5,5)


# pass keyword
# it reserve the loop or function or statemet,etc.
def car(): # here will be no error because the pass function says that i will use this function later
    pass

# ARGUMENTS
# 1.DEFAULT ARGUMENT-> the value assigned to the parameters
def average(a=6,b=4): # value assiging with the parameters
    print("The average of two number is:",(a+b)/2)

average(1,5) # if value passes in argument then ignore the default values

# 2.KEYWORD ARGUMENRT->PASSING VALUE TO FUNCTION EITH VERIABLE NAME
def sum(b,a=5): # parameter without default follow the paramter with default
    return a+b

print("sum of two numbers is:",sum(b=7))


# 3.VARIABLE LENGTH ARGUMENT->can any number of arguments but asterisk(*) should be put before it

def avg(*numbers): # can take any number of argument and form a tuple
    sum=0
    for i in numbers:
        sum+=i
    print("average=",sum/len(numbers))

avg(2,3,4,5,6)

def name(**name): # take argument as a dictionary
    print(name)
    print(name.keys()) # print all keys in dictionary
    print(name.values()) # print all values in dictionary
    print(name.items()) # print all items in dictionary

name(fname="krishna",lname="shirgire")


# **********RECURSSION**********
# when a function calls itself

def factorial(n):
    if n==1 or n==0:
        return 1
    return n*factorial(n-1)

print("factorial:",factorial(6))    

# finding fibonacci number at n
def fibonacci(n):
    fib1=0
    fib2=1
    if n==1:
        return fib1
    elif n==2:
        return fib2
    else:
        fib3=fibonacci(n-1)+fibonacci(n-2)
        return fib3
    
print(fibonacci(5))

# printing fibonacci sequence using loops
def fib(n):
    fib1=0
    fib2=1
    i=3
    if n==1:
         print(fib1)
    else:
        print(fib1,end=",")
        print(fib2,end=",")
        while i<=n:
            fib3=fib1+fib2
            print(fib3,end=",")
            fib1=fib2
            fib2=fib3
            i+=1
fib(7)

print()
# enumerate function
# it allows to use in loop to iterate through list,string,tuple end it return the the element and index too
l1=[1,2,3,4,5,6]
print("Enumerate for list")
for index,el in enumerate(l1): # due to enumerate function index stored in index and element store in el
    print(f"element at index {index} is {el}")


print("Enumerate for string")
s1="krishna"
for v in enumerate(s1): # due to enumerate function index and element stored in the form of tuple in v
    print(v)

# LAMDA FUNCTIONS ->function with no name has only one expression
# lambda arguments: expressing

square=lambda x:  x**2
print(square(5))

cube=lambda x:x**3
print(cube(3))

square_root =lambda x:x**0.5
print(square_root(4))

cube_root = lambda x:x**(1/3)
print(cube_root(8))

avg=lambda x,y:(x+y)/2
print(avg(2,3))

# passing function as an argument
def add(fx,val):
    return 6+fx(val)

print(add(square,3))

# MAP ,FILTER ,REDUCE
# 1. map(function_name,sequence) -> by this the function is appllied to every element of the sequence
l=[1,3,5,7,9]
def double(x):
    return x*2

new_l=list(map(double,l)) # here the double function is applied to every element in the list "l" and list() convert it into list
print(new_l)

l_str=["2","3","4","5","6"]
l_int=list(map(int,l_str)) #the int function applied to every element in the list which is in string and convert into integer
print(l_int)

l_float=list(map(float,l_str)) # convert all string into float
print(l_float)

l_oct=list(map(oct,list(map(int,l_str)))) # inner map convert string into int and list convert into list and outer map convert int to oct
print(l_oct)

l_hex=list(map(hex,l_int)) # convert int into hex-decimal
print(l_hex)

# passing lambda function as an argument to map function
l=[1,2,4,3,5,6]
n_l=list(map(lambda x:x*x,l)) # here lambda make square of the integer
print(n_l)


# 2. filter -> it filters the elements which are true

def val_g_3(x): # return true if value is grater than 3
    return x>3
l=[1,2,4,3,5,6]
n_l=list(filter(val_g_3,l)) # filter function return the value which are true and don't return which are false
print(n_l)

# lambda function in filter function
l=[1,-1,3,-5,8,-7,9,-9,8,5]
n_l=list(filter(lambda x:x<0,l)) # this filter function return all values which are negative
print(n_l)

# reduce -> first we have to import it from functools module
# it reduces the list 
from functools import reduce
l=[1,2,3,4,5]
n_l=reduce(lambda x,y:x+y,l) # return only one value and return the sum of all numbers in the list
print(n_l)

m_l=reduce(lambda x,y:x*y,l) # return the multiplication of all numbers in the list
print(m_l)

# DECORATERS -> take a function update it and return the function

def greet(fx):
    def mfx():
        print("hi this is start of function")
        fx()
        print("end of function")
    return mfx

@greet
def hello():
    print("hello")

hello()


# generators -> is a function used to generate values on the fly, It doesn't store the value it generate it on the fly
#            -> generator can created by using yeild keyword
   #-->    yeild statement returns a value from the generator and suspend the execution of function until the next value is requested

def my_generator():
    for i in range(5):
        yield i
    
gen=my_generator()
print(next(gen)) # here the my_generation function exicute but the itearation first time only
print(next(gen)) # here the my_generation function exicute but the itearation second time only
print(next(gen)) # here the my_generation function exicute but the itearation third time only

# print("to check")

print(next(gen)) # here the my_generation function exicute but the itearation fourth time only
print(next(gen)) # here the my_generation function exicute but the itearation fifth time only


# for j in gen:
#     print(j)


# Function caching -> used when a function called many times for a same value 
import functools
import time
@functools.lru_cache(maxsize=None) # memoize the result of below function for speccific value and next time same value enterd dont run the function just return the value
def calc(n):
    time.sleep(4)
    return n*n

print(calc(5))
print(calc(10))

print(calc(5))
print(calc(10))
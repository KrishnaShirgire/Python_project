# class programmer():
#     company = "Microsoft"
#     # constructor (dunder method)
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary = salary
    

#     def setinfo(self):
#         self.id=input("Enter id: ")
#         self.surname = input("Enter surname: ")
    
#     # decoretor
#     @staticmethod
#     def greet():
#         print("Entered data")
#     def getinfo(self,id,surname):
#         print(f"Employee name is {self.name} and surname id {self.surname} and salary is {self.salary} and id id {self.id} and company is {self.company}")

# e1=programmer("sid",12000)
# e1.setinfo()
# e2=programmer("viraj",13000)
# e2.setinfo()
# e1.greet()
# e1.getinfo(e1.id,e1.surname)
# e2.getinfo(e2.id,e2.surname)



class calculator():
    def square(self,n):
        return n*n
    
    def cube(self,n):
        return n*n*n
    
    def square_root(self,n):
        return n**0.5
    
c=calculator()
# print("Square is : ",c.square(5))
# print("cube is : ",c.cube(5))
# print("Square root is : ",c.square_root(25))



# class test():
#     a=25

# t1=test()
# t1.a=0
# print(t1.a)




# class train():
#     tickets=50
#     def book(self,n):
#         if self.tickets>int(n):
#             self.tickets-=int(n)
#             print("Ticket booked succesfully")
#         else:
#             print("Tickets not available")
    
#     def check_tickets(self):
#         print(f"nuber of tickets available are : {self.tickets}")

# t1=train()
# n=int(input("Enter 1 if want to book ticket enter 2 if want to know no. of tickets: "))
# if n == 1:
#     k=int(input("Enter no. of ticket you want to boook : "))
#     t1.book(k)

# elif n ==2:
#     t1.check_tickets()

# else:
#     print("Enter valid choice")


# class check():
#     val = 10
#     def test(k):
#         print(f"value is {k.val}")

# c1=check()
# c1.test()


#  Single Inheritance
class advance_calculator(calculator):
    def area_of_circle(self,n):
        return (22/7)*n*n
    
# ac1=advance_calculator()
# print(ac1.square(2))
# print(ac1.cube(2))
# print(ac1.square_root(9))
# print(ac1.area_of_circle(7))

# Multiple Inheritance
class pro_calculator(advance_calculator,calculator):
    @staticmethod
    def area_of_rectangle(l,b):
        return l*b

# ac2=pro_calculator()
# print(ac2.square(2))
# print(ac2.cube(2))
# print(ac2.square_root(9))
# print(ac2.area_of_circle(7))
# print(ac2.area_of_rectangle(7,5))

# Multi-level Inheritance
class advanced_plus_calculator(advance_calculator):
    @staticmethod
    def sum(a,b):
        return a+b

# apc1=advanced_plus_calculator()
# print(apc1.square(2))
# print(apc1.cube(2))
# print(apc1.square_root(9))
# print(apc1.area_of_circle(7))
# print(apc1.sum(2,3))

# super keyword
class child():
    def __init__(self):
        print("This is constructor of child class")

class parent(child):
    def __init__(self):
        super().__init__()
        print("This is constructor of parent class")

class grand_parent(parent):
    def __init__(self):
        super().__init__()
        print("This is constructor of garnd parent class")

# p=grand_parent()


# class method
class  value:
    val=5
    @classmethod # because of this it shows the class attribute
    def show(cls):
        print(f"Value  of val {cls.val}")

# v=value()
# v.val=45
# v.show()

# property decorator (encapsulation and abstraction)
class example():
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]

# ex=example()
# ex.name="siddhant bharti"
# print(ex.fname,ex.lname)

# operator overload
class uses():
    def __init__(self,n):
        self.n=n

    def __add__(self,num):
        return self.n+num.n
    
    def __sub__(self,num):
        return self.n-num.n
    
    def __mul__(self,num):
        return self.n*num.n
    
    def __truediv__(self,num):
        return self.n/num.n
    
    def __floordiv__(self,num):
        return self.n//num.n
# n=uses(6)
# m=uses(2)
# print(n+m)
# print(n-m)
# print(n*m)
# print(n/m)
# print(n//m)


class twodvector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    def show(self):
        print(f"{self.i}i+{self.j}j")

class threedvector(twodvector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k
    
    def show(self):
        print(f"{self.i}i+{self.j}j+{self.k}k")
# two=twodvector(5,6)
# two.show()
# three=threedvector(2,3,4)
# three.show()


class animal:
    def name(self):
        print("Pet")

class pet(animal):
    def brid(self):
        print("Dog")

class dog(pet):
    def bark(self):
        print("Bark")
    
# o=dog()
# o.name()
# o.brid()
# o.bark()


class employee:
    salary=120000
    @property
    def increement(self):
        return self.sal

    @increement.setter
    def increement(self,val):
        self.sal=self.salary*(val/100)+self.salary

# e1=employee()
# e1.increement=10
# print(e1.sal)

class complex:
    def __init__(self,r,i):
        self.re=r
        self.im=i
    
    def __add__(self,other):
        return complex(self.re+other.re,self.im+other.im)
    
    def __str__(self):
        return f"{self.re} + {self.im}i"
    
    def __mul__(self,other):
        return complex(self.re * other.re - self.im * other . im , self.re * other.im + self.im * other.re)
    
    def __str__(self):
        return f"{self.re} + {self.im}i"

# c1=complex(2,3)
# c2=complex(4,5)
# print(c1+c2)
# print(c1*c2)

class vector:
    def __init__(self,i,j):
        self.i=i
        self.j=j
    
    def __add__(Self,other):
        return f"{Self.i+other.i}i + {Self.j+other.j}j"
    
    def __mul__(self,other):
        return f"{self.i*other.i}i + {self.i*other.j}j"
    
    
    
# v1=vector(2,3)
# v2=vector(4,5)
# print(v1+v2)
# print(v1*v2)


class vec:
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k
    
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    
# vec1=vec(1,2,3)
# print(vec1)


class length:
    def __init__(self,l):
        self.l=l

    def __len__(self):
        return len(self.l)

# l1=length([1,2,3,4])
# print(len(l1))


#  number guessing game
# import random
# count = 0
# ans=random.randint(1,1000)
# choice=int(input(" Enter 0 if want to quit the game && Enter the guess: "))
# while(choice != 0):
#     if (ans==choice):
#         print(f"Your guess is correct and you took {count} chances")
#         break

#     elif(ans<choice):
#         print(f"Your guess is higher than the actual")
#         count+=1
#     else:
#         print(f"Your guess is lower than the actual")
#         count+=1
#     choice = int(input("Guess another number : "))


# walrus operator (:=) -->> allows you to assign value to variable as part of exspression
# if (n:= len([1,2,3,4,5])>3): # here using walrus operator the is assigned to n in the expression
#     print("length of list is more than 3")

# match case
# def matches(n):
#     match n:
#         case 2:
#             return "no. is 2"
#         case 3:
#             return "no. is 3"
#         case 4:
#             return "no. is 4"
#         case _:
#             return "no match found"

# print(matches(5))


# opening multiple files using single with statement

# with (
#     open("word.txt","r") as f1,
#     open("word1.txt","r") as f2
# ):
#     data1=f1.read()
#     data2=f2.read()

# print(data1)
# print(data2)


# exception handeling -->> cah handel exception and stop to corrupt all the program

# try:
#     n=int(input("Enter a number : "))
#     print(n)
# except Exception as n:
#     print(n)

# raising a error -->> we can raise a error on our own
# a=int(input("Enter first number : "))
# b=int(input("Enter second number : "))
# if (b==0):
#     raise ZeroDivisionError("any number cant be divided by zero")
# else:
#     print(f"division of a and b is {a/b}")


# try with else
# try :
#     a=int(input("Enter a number: "))
#     print(a)
# except Exception as e:
#     print(e)

# else:
#     print("This else executed only when try execute successfully otherwise not executed")


# try with finally -->> mainly uses in function 
# def exam():
#     try:
#         a=int(input("Enter a numbetr : "))
#         print(a)
#         return
#     except Exception as e:
#         print(e)
#         return
#     finally:
#         print("This finally run inspite of the try or expect run or not if they return then also it run")

# exam()

# __name__ -->> shows main if program run in original module if it is imported then show __name__
# from functions import geo_mean
# geo_mean(2,3)
# print(__name__)


# global -->> this keyword change variable value globally
p=23
def fun():
    global p
    p=10
    print(p)

# fun()
# print(p)

# enumerate function -->> treturn index and item
# l=[1,2,3,4,5]
# for index,item in enumerate(l):
#     print(f"item at index {index} is {item}")

# list comprehension
# l1=[1,2,3,4,5,6,7,8,9,10]
# newl=[i for i in l1 if i%2==0]
# print(newl)

# l=[1,2,3,4,5,6,7,8,9]
# for ind,el in enumerate(l):
#     if (ind == 2 or ind == 4 or ind == 6):
#         print(f"value at {ind} is {el}")

# n=int(input("Enter a number : "))
# l=[ n*i for i in range(1,11)]
# print(l)

# a=int(input("Enter a number : "))
# b=int(input("Enter a number : "))
# if b!=0:
#     print(a/b)
# else:
#     raise ZeroDivisionError("infinite")

# try:
#     print(a/b)
# except Exception as e:
#     print(e)


# n=int(input("Enter a number : "))
# l=[ n*i for i in range(1,11)]
# with open("tabels1.txt","w") as f:
#     f.write(str(l))

# virtual environment -->> if i install pandas in this global python and again i want to install the previous version for some reason and i installed it
                      #-->> but the installed will gone so if i want keep both so i just build virtual environment and install pandas in that envirnoment

# to activate env -->> .\env\scripts\activate.ps1
# pip freeze -->> is a command to know which pacakge are installed in python
# pip freeze > requirements.txt -->> all packages info go in to the the requirements.txt

# lambda functions

# square = lambda x : x*x
# print(square(5))

#join method
# l=["viraj","siddhant","ajit"]
# new="-".join(l)
# print(new)

# format function 
# a="{0} is a good {1}".format("krishna","boy")
# print(a)

# map -->> apply function every element of input list
# l=["1","2","3"]
# nl=list(map(int,l))
# print(nl)

# l="krishna"
# nl=list(map(str,l))
# print(nl)

#filter
# def check(n):
#     if n%2==0:
#         return n
#     return

# l=[1,2,3,4,5,6,7,8]
# nl=list(filter(check,l))
# print(nl)


# reduce -->> have import from functool module
# from functools import reduce
# l=[1,2,3,4,5,10]
# sum=lambda a,b:a+b
# print(reduce(sum,l))


# def div(n):
#     if n%5==0:
#         return n
#     return
# l=[2,3,5,10,12,15]
# nl=list(filter(div,l))
# print(nl)

# from functools import reduce
# def greater(a,b):
#     if a>b:
#         return a
#     return b

# l=[1,2,3,4,3,2,7,8,9,4,4,5]
# r=reduce(greater,l)
# print(r)



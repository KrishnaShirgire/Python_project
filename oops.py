# *********OBJECT ORIENTED PROGRAMMING*********
# prigramming
# 1. -> procidrual programming (what we are doing till now)
# 2. -> object oriented programming (map the real world scenarios) -> creating claases,objects,methods
# ..class -> it is blueprint for all the objects
# ..object -> data of different people,source under a single class
# ..methods -> are the actions which object will perform

# creating a class -> use class keyword
class student:
    name="krishna"
    age=20
    roll_no=70
    # witing method in the class using def keyword
    # self parameter is refrence current instance in a class and used to access variables that belongs to class
    def info(self):
        print(f"{self.name}'s age is {self.age} and roll no. if {self.roll_no}")

# creating a object
s1=student()
print(s1.name, s1.age,s1.roll_no,sep="->")
s1.info()
student.info(s1) # we can call method by class name also

# changing names in class by using other object
s2=student()
s2.name="viraj" # if these data is not given to s2 then the deafault data i.e. krishna,20,70 were assigned to s2
s2.roll_no=71

print(s2.name, s2.age,s2.roll_no,sep="->")
s2.info()



# making a new class and objects
class employee:
    # constructor always return none
    # 1. default constructor -> dont get any argument except self
    # 2. parametrised constructor -> take the parameters 
    def __init__(self,name,id): # constructor get 3 arguments first->object ,second->name,third->id
        print("Hey i am get invoked")
        self.name=name
        self.id=id
    def e_d(self):
        print(f"{self.name}'s id is {self.id}")

e1=employee("krishna",1234) # whenever a object is build the constructor get invoked and this argument get passed to the constructor
e1.e_d()


# getters and setters

class work:
    def __init__(self,value):
        self.v=value
    def show(self):
        print(f"value is {self.v}")

    @property # this is a decorator used to define a getter which makes the method behave like attribute(assign the value to method_name)
    def ten_value(self):
        return 10*self.v
    @ten_value.setter # this is a decorator is used to define a setter for the attribute (value can be changed in the object)
    def ten_value(self,new_value):
        self.v=new_value
     
w1=work(10)
w1.ten_value=67
w1.show()


# INHERITANCE -> used when we are building a new class using the old by keeping the some basic attributes and extending new
class student:
    def __init__(self,name,roll_no):
        self.name=name
        self.roll_no=roll_no
    
    def show(self):
        print(f"The student name is {self.name} and his roll  no. is {self.roll_no}")

s1=student("krishna",70)
s1.show()

s2=student("viraj",71)
s2.show()

# if i want to change the class name simply i can't change because it also raise error in objects
# so i have to use inhertance to change and add to new data

class student_det(student):
    def showlang(self):
        print("This is a new class which also have the all method of student class")
    

s3=student_det("siddhant",75) # new object in student_det
s3.show()
s3.showlang()

# ACCESS MODIFIERS/SPECIFIERS
# to access a variable,methos in a specific limits -> by default it is public
# 1.public -> can be accessible out of the class
# 2. private -> accesible only in the class , indirectly can be accessible(__)
# 3. protected -> can be acceseble only by class or it subclass(_)

# public -> any object  veriable follwed by self keyword is public
class state:
    def __init__(self):
        self.name1="maharashtra" # public variable (public access modifieeer)
        self.__name2="kerela" # privcate variable (private access modifieeer)
        self._name3="telangana" # protected
    
    def _protected(self):
        print("this is a protected method only used by the class or subclass")

s1=state()
print(s1.name1)
# private -> can't be accesed out of the class directly--> to make it private just put two double underscore before the variable name or method
try: 
    print(s1.__name2)
except:
    print("the variable is private")
# to access indirectly a private veriable,methode use -> (objectname_classname__variablename)
print(s1._state__name2) # now indirectly we accessed it this is called "NAME MANGLING"

# protected --> to make protected use single underscore before the variable,method
print(s1._name3)
s1._protected()

class cities(state):
    pass

s2=cities() # object by the subclass of the original class
print(s2._name3)
s2._protected()


# staticmethod neither belong to class nor instance(object) --> here no need use self as refrence
class country:
    def __init__(self,name):
        self.name=name
        
    @staticmethod # no need to write self parameter
    def c_upper(name):
        return name.upper()

c1=country("india")
print(c1.name)
print(c1.c_upper(c1.name)) # here i called the static method by using instance name
print(country.c_upper(c1.name)) # here i called the static method by using class name


# INSTANCE VARIABLES AND CLASS VARIABLES
# 1. instance variable --> used when work is associated with only one object
# 2. class variable --> used when work associated with all the objects in the class

class students:
    college="MIT alandi" # class variable
    def __init__(self,name,rank):
        self.name=name # instance variable can changed by the object name
        self.rank=rank # instance variable can changed by the object name
    
    def info(self):
        # here the self.college first look for instance variable if present then print that if not than look for class veriable
        # in second object s2 instance variable was present so  it printed taht but in first it was not so it printed class veriable
        print(f"The student {self.name} in {self.college} got rank {self.rank}")

s1=students("krishna",1)
s1.info()
s1.name="viraj" # we can change name because it is a instance variable, we can't change college because it ia a class variable
s1.info()
print(s1.college)
print(students.college)

s2=students("viraj",2)
s2.info()
s2.college="modern" 
s2.info()

# class methods
# make first argument as class not self(instance) and can make changes in class arguments
class student:
    state="Andra pradesh"
    def show(self):
        print(f"name is {self.name} lives in {self.state}")
    
    @classmethod # class decorator now this below method is class method and this can able to change name of atate
    # classmethod provide a class i.e. the self now it is a class not an instance
    def changestate(self,state):
        self.state=state

s1=student()
s1.name="krishna"
s1.show()
s1.changestate("maharastra")
s1.show()
print(student.state)


# class method as altenative constructors
class shop:
    def __init__(self,employee,salary):
        self.employee=employee
        self.salary=salary

    @classmethod
    def fromstr(cls,string):
        return cls(string.split("-")[0],int(string.split("-")[1]))
    
e1=shop("maroti",10000)
print(e1.employee)
print(e1.salary)

# if object is a string i.e. -> "madhav-10000" -> so i have to use split function
string="madhav-10000"
e2=shop(string.split("-")[0],int(string.split("-")[1]))
print(e2.employee)
print(e2.salary)
# so if i have to deal like this example more there is one way i can directly make change in init method in the class,but it will affect other example like e1

# so for there is a solution i.e. class method as altenative
new_str="keshav-12000"
e3=shop.fromstr(new_str) # here new_str passes in the fromstr method there it get seperated as the method is classmethod cls behave like a class 
print(e3.employee)
print(e3.salary)

# dir , __dict__ , help  --> this helps to know information about class or object and know how to use

# 1. dir() -> help to know about the attributre in the objects,etc.., also have dunder method(method which have __ at start and end)
x=[1,2,3]
print(dir(x))
# to know about particular attribue or method just do the following
print(x.__add__)

# 2. __dict__ -> is a attribute show all the things in the class stored by self.
class dict_a:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def additional(self):
        self.roll=70
d1=dict_a("krishna",20)
print(d1.__dict__)

# 3. help() -> use to know everything about class object or anything
# print(help(d1))


# super keyword -> sometimes we have to call parent class method from the child class then we use super keyword
class parent:
    def parent_me(self):
        print("This ia parent method from parent class")

class child(parent):
    def child_me(self):
        print("This is a child method from child class")
        super().parent_me() # here the super keyword goes one step up in parent class and call the parent method -> method1 to do
    def parent_me(self):
        return super().parent_me() # here the super keyword goes one step up in parent class and call the parent method -> method2
    
c1=child()
c1.child_me()
c1.parent_me() # first it will look in the child calss weather the method exists or not if exists then call if not then go in parent class

# calling a parent class constructor 
class country:
    def __init__(self,country,state):
        self.country=country
        self.state=state

class cities(country):
    def __init__(self, country, state,city):
        super().__init__(country, state) # this will call init constructor of country class
        self.city=city

city=cities("india","maharashtra","nanded")
print(city.country)
print(city.state)
print(city.city)

# maigc/Dunder method -> start and end with double underscor(__)
# . they defined in the clases
# . their purpose is to do special work 

# 1. __len__
class student:
    name="krishna"
    def __len__(self): #1 help to use len()
        i=0
        for c in self.name:
            i+=1
        return i

    def __str__(self): #2 can be used as str()
        return f"student name is {self.name}"
    
    def _repr__(self): # can be used as repr()
        return f"student : {self.name}"
    
    def __call__(self): # this make an onbject callable
        print("I can make object call able")

s1=student()
print(s1.name)
print(len(s1)) # we used len method because we defined it in class student if we didn't defined it shows an error
print(str(s1)) # here because of the str method the "student name is krishna" will print
print(repr(s1)) # here we called the repr method
s1()

# Method overriding -> is a method in a child class to change in parent class

class rec:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def r_a(self):
        return self.x*self.y

class tra(rec):
    def __init__(self,x,y):
        self.a=x
        self.b=y
        super().__init__(self.a,self.b)

    def area(self):
        return super().r_a()/2

class rec2(tra):
    def __init__(self,x,y):
        self.p=x
        self.q=y
        super().__init__(self.p,self.q)

    def area_rec(self):
        return 2*super().area()
rec1=rec(3,5)
print(rec1.r_a())
tra1=tra(3,5)
print(tra1.area())
rec2_1=rec2(3,5)
print(rec2_1.area_rec())


# single inheritance ->  a class is made from one other class
class Animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species

    def make_sound(self):
        print("sound made by the animal")
class cat(Animal):
    def __init__(self,name,species,breed):
        super().__init__(name,species)
        self.breed=breed

    def make_sound(self): # this is called overridng
        print("MEOW!")

a1=Animal("dog","animalia")
a1.make_sound()
print(a1.name)
print(a1.species)
c1=cat("cat","animalia","labrador")
c1.make_sound()
print(c1.name)
print(c1.species)
print(c1.breed)

# multiple inheritance -> a class formed from the teo or more than two other classes
class University:
    def __init__(self,university):
        self.university=University
    
    def show(self):
        print(f"the university name is {self.university}")

class College:
    def __init__(self,college):
        self.college=College

    def show(self):
        print(f"the college name is {self.college}")

class Name(University,College):
    def __init__(self, university,college,name):
        self.university=university
        self.college=college
        self.name=name
        
    def __str__(self):
        return f"Name of the university is {self.university},Name of the college is {self.college}, Name of the student is {self.name}"

obj=Name("savitibai phule","Mit alandi","krishna")
print(obj)
obj.show() # the show in University is called because while defining class Name we first used University and after College


# Multilevel inhertance ->  is a derived class derived from the derived class 
class Grand:
    def __init__(self,grand):
        self.grand=grand

    def show(self):
        print(f"Name of grand father is {self.grand}")

class Parent(Grand): # formed from the Grand class
    def __init__(self,grand,parent):
        self.parent=parent
        super().__init__(grand)
    
    def show(self):
        Grand.show(self)  # here i accesed the show of Grand by name of the class so i passed the self parameter
        print(f"Name of garnd father is {self.grand}, Name of the father is {self.parent}")

class Son(Parent): # formed from the Parent class
    def __init__(self,grand,parent,son):
        super().__init__(grand,parent)
        self.son=son

    def show(self):
        super().show() # here i accesed the show of Parent by super keyword so no self passed
        print(f"Name of grand father is {self.grand}, Name of father is {self.parent}, Name of son is {self.son}")

# grand=Grand("Pandu")
# grand.show()
# parent=Parent("Pandu","Arjun")
# parent.show()
son=Son("Pandu","Arjun","Abhimanyu")
son.show()



# Hybrid and Heirarcheil inheritance

# 1. Hybrid inheritance -> is the combination of single inheritance and multiple inheritance
# example of Hybrid inheritance
class Baseclass:
    pass
class Single_inheritance(Baseclass):
    pass
class Derived1(Baseclass):
    pass
class Multiple_inheritance(Single_inheritance,Derived1):
    pass

# 2. Heirarcheil inheritance -> is type og inheriyance where mutiple sub-subclasses inherited from a base class
# Example of Heirarcheil inheritance 
class Baseclass:
    pass
class D1(Baseclass):
    pass
class D2(Baseclass):
    pass
class M1(D1):
    pass
class M2(D1):
    pass
class M3(D2):
    pass
class M4(D2):
    pass
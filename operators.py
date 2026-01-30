# operators

# 1.arithmatic operators (+,-,*,/,%,**,//)
print(3+4) # simple addition(+)
print(7-3) # simpe substraction(-)
print(3*4) # simple multiplication(*)
print(7/2) # simple division(/)
print(6%2) # give the remainder after dividing 6 by 2 (%)
print(2**3) # give exponential of 2 to the power 3(**)
print(7//3) # foor dision give the integer value after dividing 7 by 3(//)

# 2.conditional operators or comparision operator (==,!=,>,>=,<,<=)
print(2==2) # check weather two values are equal or not if yes return true otherwise false
print(2!=2) # check weather two values are not equal or not if yes return true otherwise false
print(2>2) # check weather first value is greater than the other or not if yes return true otherwise false
print(2>=2) # check weather first value is greater equal to the other or not if yes return true otherwise false
print(2<2) # check weather first value is lesser than the other or not if yes return true otherwise false
print(2<=2) # check weather first value is less or equal to the other or not if yes return true otherwise false

# 3. "in" and "not in" operator (in,not in)
# a."in" -> if left oprand is present in right then return true otherwise false
# b."not in" -> if left oprand is not present in right then return true otherwise false
list1=[1,3,5,7,9]
if 2 in list1:
    print("yes")
else:
    print("no")

if 2 not in list1:
    print("yes")
else:
    print("no")

if "rish" in "krishna":
    print("yes")
else:
    print("no")


# 4.logical operators (and,or,not)
# and -> all conditions must be true
# or -> one of them must be true
# not -> change result from true to false anf false to true
a=2
b=3
print(a%2==0 and b%2==0) # only one is true so result is false
print(a%2==0 or b%2==0) # one of them is true so result is true
print(not a%2==0) # condition is true but because of not result if false


# 5. assignment operator -> (+=,-=,*=,/=,**=,//=,%=)
x=5
y=6
x+=y # meaning is x=x+y now x=11
print(x)
x-=y # meaning is x=x-y now x=5
print(x)
x*=y # meaning is x=x*y now x=30
print(x)
x/=y # meaning is x=x/y now x=5
print(x)
x**=y # meaning is x=x**y now x=15625
print(x)
x//=y # meaning is x=x//y now x=2640
print(x)
x%=y # meaning is x=x%y now x=0
print(x)

# 6. is and not is operators -> (is,not is)
# 1. "is" -> compare the location of the two operands
# 2.  "not is" -> compare the location of the two operands

x=5
y=5
print(x is y) # this will give true because 5 is constant and can't be changed so have same location i.e any value is immutable it will return true until they differ in there value

a=[1,2,3]
b=[1,2,3]
print(a is b) # answer is false because the value may be same but location is different
b=a
print(a is b) # value is true because we are asigining the location of list a to b

# WALRUS OPERATOR(:=) -> is used to assign a value wuthin a expression
print(a:=2) # by this operator 2 assigned to a and a gets print

# input by valrus operator
# print(n:=int(input("enter a number:")))

# k=[]
# while (l:=input("Enter elements:")!="quit"):
#     k.append(l)

# print(k)
#*****************IF ELSE***********
#decision making statement
#1.  if
#2.  if...else
#3.  if ..elif ..else
#4.  nested if .. else

#1.
k=33
if k>0:
    print("It is positive")

# 2.
a=21
if a>18:
    print("You can drive")
else:
    print("you can't drive")


#3.
num=999
if num>0:
    print(num,"is positive")
elif num==0:
    print(num,"is zero")
else:
    print(num,"is negative")

#4.
n=5
if n>0:
    print("n is positive")
    if n%2==0:
        print("n is even")
    else:
        print("n is odd")
else:
    print("n is negative")

# if .. else.. in one line
a=5 
b=10
print("A") if a>b else print("=")  if a==b else print("B") # here if and else is compulsary
c=9 if a>b else 0
print(c)
print(a) if a>b else ""
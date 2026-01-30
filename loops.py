# ******************LOOPS*************
# 1.FOR LOOP
# iterate over a sequence // Also used in transversing in lists,tuple,strings

name="krishna"
for i in name:
    print(i,end=",")

print()
list1=["apple","mango",2,True,3.14]
for i in list1:
    print(i,end=",")

print()
fruits=["Apple","Mango","Banana","Watermelon"]
for fruit in fruits:
    for char in fruit:
        print(char,end=",")
    print()


#*********RANGE()********
# range(start,end,step)
# 1.start->optional,default=0,included
# 2.end->mendatory,excluded
# 3.step->optional,default=1

for i in range(1,11,2):
    print(i)

# table
n=3
for i  in range(1,11):
    print(n,"x",i,"=",n*i)

# 2.WHILE LOOP
# used for iterations
i=0
while i<6:
    print(i)
    i+=1

i=5
while i>0:
    print(i)
    i-=1

num=211
while num<=100:
    print(num)
    num=int(input("Enter number: "))


# ELSE WITH THE LOOPS
#      else exicute when loop completes but when it forcefully stopped by break statement then it will not execute
# 1. With while loop
i=0
while i<6:
    if i==6:
        break
    print(i)
    i+=1
   
else:
    print("6 is not printed")


# BREAK AND CONTINUE STATEMENT
# 1.BREAK
# exit out of the loop at particular condition

i=1
while i<11:
    if i==6:
        break
    print(i)
    i+=1

# 2.continue
# exit one iteration
for i in [1,2,3,4,5,6]:
    if i%2==0:
        continue
    print(i)


# format sting in loop
for x in range(5):
    print("iteration number {} in for loop".format(x+1))
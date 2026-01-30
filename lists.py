# ****LISTS*******

# list is a datatype
l=[] # empty list
l1=[1,"code",3.14,True,5,6+3j]
# printting whole list
print(l1)
print(l1[:])
print(l1[0:len(l1)])
# indexing -> starts with 0 to len(list)-1
# accessing
print(l1[0])
print(l1[1])
print(l1[2])
# negative indexing -> start from -1 at the end and decrease till the first
print(l1[-1])
print(l1[-2])
# list  slicing [start:end:jump] 
# 1.start -> optional,default=0,included
# 2.end -> optional,default=len(list),excluded
# 3.jump -> optional,default=1
print(l1[2:6]) # print the element between 2 and 6 but 6 not including
print(l1[-5:-2])

# list using in and not in operator
if "code" in l1:
    print("yes")
else:
    print("no")


# LIST COMPREHENSION -> creating list from another iterable statement
lst=[i for i in range(5)] # create a list of integer 0,1,2,3,4
print(lst)
lst1=[i*i for i in range(1,11) if i%2==0] # crate a list of squares of even integer 0,2,4,6,8,10
print(lst1)

# LIST METHODS
l2=[1,"program",3.14,False]

# 1. append() -> append the element at end of list
l2.append("python")
print(l2)

l3=[54,45,2,6,3]
# 2. sort() -> sort the list from lowest to highst number
l3.sort()
print(l3)

# 3. sort(reverse=True) -> sort list in deescending order
l3.sort(reverse=True)
print(l3)

# 4. reverse() -> reverse the existing list
l2.reverse()
print(l2)

# 5. index() -> return the of first occurance of element in the list
k=l2.index(False)
print(k)

# 6. count() -> count the number of occurance of the element and return it
m=l2.count("python")
print(m)

l4=l2
l4[0]="java" # these also changes in l2 to avoid this we use copying,cloanini list
print(l2)

# 7. copy() -> these copy one list to other
l5=l2.copy()
l5[0]="python" # here the changes occur in only l5
print(l5)
print(l2)

l6=l2[:] # here the l2 element get cloaned to l6 list
l6[0]="python" # this change does not affect to l2
print(l6)
print(l2)

# 8. insert(index,element) -> insert element in the list at particular index
l6.insert(0,"java")
print(l6)

# 9. extend() -> concatinate two lists
l1.extend(l6) # append whole l6 list to l1
print(l1)
print(l2+l6) # these work as on strings like concatinating lists
print(l2*5) # print l2 list 5 times this also work on strings
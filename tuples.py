# **********TUPLES********

# it is immutable (if you want change tuple first convert in list and make changes and convert back it into tuple)

t1=() # empty tuple
print(t1)
t2=(2,) # tuple with single element if comma(,) were not present then it is treated as integer*+
0
print(t2)
tup=(1,2,3.14,True,"python")
print(tup)
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])
# also can use negative index
# can use "in" and "not in" operator too

# slicing [start:end:jump]
tup1=tup[1:4] # return the sliced part doesn't chane original
print(tup1)

# tuple methods

# 1.len() -> return the length of tuple
k=len(tup)
print(k)

# 2. concatenatig tuples
tup2=tup+tup1
print(tup2)

# 3. count() -> count the number of occurance 
m=tup2.count(2)
print(m)

# 4. index(ele,start_index,end_index) -> return first occurance of the element, if not found then raise valueerror
# start_index -> optional,default=0,
# end_index -> optional,default=len(tuple)
m=tup2.index(2)
print(m)
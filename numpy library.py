import numpy as np
# creating  a array (arr) by passing list in array function
arr=np.array([1,2,3])
l=[4,5,6]
print(arr)
print(l)

# arrange(start,end) --> create a array in the range (start included , end not included)
arr=np.arange(1,9)
print(arr)

# ndim() --> shows the dimension of array
print(arr.ndim)


# creating two dimensional array and getting the dimenson of array
print(np.array([[1,2,3],[4,5,6]]))
print(np.ndim([[1,2,3]]))


print(np.array([[1,2,3],[4,5,6],[7,8,9]]))
print(np.ndim([[1,2,3],[4,5,6],[7,8,9]]))


# creating multi-dimensional array using ndmin
arr=np.array([1,2,3,4],ndmin=10)
print(arr)


# creating array with zeros using zeros(dimensions)
arr=np.zeros((4,1))
print(arr)

arr=np.zeros((3,3))
print(arr)


# creating a array eith 1 using ones(dimensions)
arr=np.ones((2,3))
print(arr)

arr=np.ones((3,3))
print(arr)


# creating a empty array using empty(dimensions) -> but the element of previous array come in this empty array
arr1=np.empty((3,2))
print(arr1)

# cresting a array with a specific range using arange(start,end,step) function
arr=np.arange(1,9,2)
print(arr)

# creating a array with diagnol one using eye(dimensions)
arr=np.eye(3,3)
print(arr)

# creating array with a specific diagnol element and dimensions
arr=np.diag((3,3))
print(arr)


# creating array with specific spaces linspace(start,end,number of element)
arr=np.linspace(0,20,num=5)
print(arr)


# creating array with random numbers
# 1. rand(dimensions) --> generate random value between 0 to 1

arr=np.random.rand(3,4)  # generate array no. betn 0 to 1 
print(arr)


# 2. randn(dimensions) --> generate a array with number close to 0 (may be +ve or -ve)
arr=np.random.randn(3,3)
print(arr)


# 3. ranf() --> genertate a array number between 0 to 1 but 1 is not included
arr=np.random.ranf(3)
print(arr) 

# 4. randint(start,end,total_numbers) --> generate a array with the given range
arr=np.random.randint(1,10,6)
print(arr)

arr=np.random.randint(1,10,(2,3))
print(arr)


# data type in numpy using "dtype"
arr=np.array([1,5,3])
print("data type:",arr.dtype)


# change in datatype using "dtype"
arr=np.array([1,2,3],dtype=float)
print(arr)
print(arr.dtype)\

# or # use a letter of that datatype
arr=np.array([1,2,3],dtype="f")
print(arr)
print(arr.dtype)


# converting of datatype using astype() 
arr=np.array([1,5,3])
arr1=arr.astype(float)
print(arr1)

# ********ARITHMATIC OPERATION IN ARRAY*********
# add --> np.add(a,b)

# one dimension
a=np.array([1,2,3])
b=np.array([4,5,6])

sum=a+b
print(sum)


sum=np.add(a,b)
print(sum)

sum += 3 # add 3 in each element of sum
print(sum)

# two dimension
a=np.array([[1,2,3],[1,2,3]])
b=np.array([[4,5,6],[4,5,6]])

sum = a + b
print(sum)

# subtract --> np.asubtractdd(a,b)

# one dimension
a=np.array([1,2,3])
b=np.array([4,5,6])

diff=a-b
print(diff)


diff -= 3 # subtract 3 in each element of diff
print(diff)

# using function of numpy
print(np.subtract(a,b))

# two dimension
a=np.array([[1,2,3],[1,2,3]])
b=np.array([[4,5,6],[4,5,6]])

diff = a - b
print(diff)

# multiply --> np.multiply(a,b)
a=np.array([1,2,3])
b=np.array([4,5,6])

multi=a*b
print(multi)

# using function of numpy
print(np.multiply(a,b))

multi *= 3 # multiply 3 in each element of multi
print(multi)

# divide --> np.divide(a,b)
a=np.array([1,2,3])
b=np.array([4,5,6])

div=a/b
print(div)

# using function of numpy
print(np.divide(a,b))

div /= 3 # divide 3 in each element of div
print(div)

# mod --> np.mod(a,b)
a=np.array([1,2,3])
b=np.array([4,5,6])

mod=a%b
print(mod)

# using function of numpy
print(np.mod(a,b))

mod %= 3 # return the modulus after dividing by 3
print(mod)

# power --> np.power(a,b)
a=np.array([1,2,3])
b=np.array([4,5,6])

pow=a**b
print(pow)

# using function of numpy
print(np.power(a,b))

pow **= 3 # return the cube of each element of pow
print(pow)

# reciprocal --> np.reciprocal(a,b)
a=np.array([1,2,3])

rec=1/a
print(rec)




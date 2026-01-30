# variables used to store data in the RAM
a=5332 # int datatype
b="krishna" # string datatype must be written in double,single or triple qoutes
c=2.52 # Float datatype 
d=True # Boolean datatype have only two valus "True","False"
e=None # None type variable
f=3+6j # Complex datatype
g=complex(3,4)
print(a)
print(type(a)) # tell datatype of the variable "type()"
print(b)
print(type(b))
print(c)
print(type(c))
print(d)
print(type(d))
print(e)
print(type(e))
print(f)
print(type(f))
print(g)
print(type(g))  # g and f are same datatype i.e. complex datatype

# list data type is ordered collection different element of different datatype and are mutable(means can be changed)
l1=[1,2,"krishna",3.14,True]
print(l1)
print(type(l1))

# tuple is ordered collection of data which is immutable(means can't be changed)
tup=(1,False,3.125,"krishna")
print(tup)
print(type(tup))

# dictionary is unordered collection od data in form of key:value pair and are mutable and it is mapped data
dict={"name":"krishna",
      "roll no.":70,
      "cgpa":8.4}
print(dict)
print(type(dict))

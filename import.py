import math # import function import the specific module and we can use this module functions by dot(.)
r=math.sqrt(9)
print(r)

from math import sqrt,pi # by from keyword no need to use math. to use functions
r= sqrt(9)*pi
print(r)

from math import sin as s # by as you can give alias to a function and use it
r=s(0)
print(r)

from math import * # this (*) will import all functions from math
r=ceil(3.4)
print(r)

import math
print(dir(math)) # it prints all variables and functions in the module in the form of a list

# you  can use function of different module created by your own

from functions import factorial,l1 # this is created by me and i am using it here
print(factorial(5))
print(l1)

# if __name__=="__main__" -> 
print(__name__) # this print where the program is running 
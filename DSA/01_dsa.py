from math import *
# backward exactracton of digits
n=153
num=n
print( "number is :",n)
# while num>0:
#     l=num%10
#     num//=10 # this floor devision return only integer part
#     print(l,end="")


# count digits
def count(n):
    c=0
    while n>0:
        c+=1
        n//=10
    return c
print("number of digit : ",count(n))
# time complexity in this case is o(log(n)->base=10)

# ----------------or---------------
def count_by_log(n):
    return int(log10(n) + 1)
# print("number of digit : ",count_by_log(n))


# reverse a number
def reverse_number(n):
    r_num=0
    k=10**(count(n)-1)
    while (n > 0):
        l=n%10
        r_num = r_num + k*l
        k/=10
        n //= 10
    return int(r_num)
print("reversed number is : ",reverse_number(n))

# ------------or--------------
def reverse_other(n):
    r=0
    while n > 0:
        l=n%10
        r=r*10+l
        n//=10
    return r
# time complexity in this case is o(log(n)->base=10)

# print("reversed number is : ", reverse_other(n))


# checking palindrome
def palindrome(n):
    if int(n) == int(reverse_number(n)):
        print( "number is palindrom ")

    else:
        print("number is not palindrome")
    
palindrome(n)


# amstronge number
def amstronge(n):
    ams=0
    c=count(n)
    while n>0:
        l=n%10
        ams+=l**c
        n//=10
    return ams

if n == amstronge(n):
    print("number is amstronge number")
else:
    print("number is not amstrong number")

# ----------or--------------
def ams(n):
    num=n
    n_o_d = len(str(n))
    re=0
    while n > 0:
        l=n%10
        re+=l**n_o_d
        n//=10
    return num == re
# if ams(n) == 1:
#     print("amstronge number")
# else:
#     print("Not an amstrong number")

# factors of a number
def factors(n):
    l=[]
    for i in range(1,n//2+1):
        if n%i == 0:
            l.append(i)
    l.append(n)
    return l
# time complexity is -->> o(n/2) - after removing (1/2) --> time complexity is approximately o(n)
print(f"Facvtors of 36 is {factors(36)}")

# ----------or (optimized solution) ---------
def opti_factors(n):
    l=[]
    for i in range(1,int(sqrt(n))+1):
        if n%i == 0:
            l.append(i)
            if i!=int(n**0.5):
                l.append(n//i)
    return l
# print(f"Facvtors of 36 is {opti_factors(36)}")


# frequency map / store
def frequency(l):
    dict1={}
    for val in l:
        c1=l.count(val)
        if val not in dict1.keys():
            dict1.update({val:c1})
        
    return dict1
#  time complexity -->> o(n^2) -> o(n) for for loop -> o(n) for count

l=[1,2,3,4,5,2,3,4,6]
print("Frequency of vals is",frequency(l))

# method 2 for frequency store
def frequency_method2(l):
    dict2={}
    for i in range(0,len(l)):
        if l[i] in dict2.keys():
            dict2[l[i]]+=1
        else:
            dict2[l[i]] = 1
    return dict2
#  time complexity -->> o(n) -> o(n) for for loop
print("Frequency of vals is",frequency_method2(l))


# method 3
def frequency_method3(l):
    dict3={}
    n=len(l)
    for i in range(0,n):
        dict3[l[i]] = dict3.get(l[i],0) + 1
    
    return dict3
print("Frequency of vals is",frequency_method2(l))


# hashing -->> pre-storing values in some datastructure
n=[1,2,3,4,2,3,5,7,9,6,7]
m=[2,111,33,4,6,8,7,2,4,10]
# problem statement is that check the occurances of elements of m in n given 
# constraints:
# 1<n[i]<=10  -->> each element in n is between 1 and 10
# 1<n<10^8  -->> number of element in n is between 1 and 10^8
# 1<m<10^8  -->> number of element in m is between 1 and 10^8

# hash_list=[0]*11 # create a list of 11 elemets with each value 0
# for i in n:  # this for loop add 1 at the index of i
#     hash_list[i]+=1

# for i in m: # prints the value at i index in hash_list
#     if i<1 or i>10:
#         print(0)
#     else:
#         print(hash_list[i])

# method 2----------
# hash_dict={}
# leng=len(n)
# for i in range(0,leng):
#     hash_dict[n[i]] = hash_dict.get(n[i],0)+1

# for i in m:
#     if i in hash_dict.keys():
#         print(hash_dict[i])
#     else:
#         print(0)


#character hashing -->> same
# constrait:
# "a"<=string[i]<="z"   # states that the character in string are between small a and small z i.e ascii value from 97 to 122
string="sjnjdjcbnhhddaaa"
check=["a","d","h"]
# hash_char=[0]*26
# for i in string:
#     hash_char[ord(i)-97]+=1

# for i in check:
#     if i >= "a" or i <= "z":
#         print(hash_char[ord(i)-97])
#     else:
#         print(0)


# method 2
# hash_char_dict={}
# leng1=len(string)
# for i in range(0,leng1):
#     hash_char_dict[string[i]] = hash_char_dict.get(string[i],0) + 1
# for i in check:
#     if i <= "z" or i >= "a":
#         print(hash_char_dict[i])
#     else:
#         print(0)


# recurssion -->> calling a functon by itself
# head recurrssion -->> first doing work in function and after that calling same function for recurssion
# time complexity -->> o(n) -> n is number of time function calls -> for one call time complexity is o(1)

# print hello 4 times
cc = 0
def greet():
    global cc
    if cc == 4:
        return
    print("hello")
    cc+=1
    greet()
# greet()

# tail recurrssion -->> first calling function and then doing our work (backtracking)
# time complexity -->> o(n) -> n is number of time function calls -> for one call time complexity is o(1)

c4 = 0
def greet():
    global c4
    if c4 == 4:
        return
    c4+=1
    greet()
    print("hello")
# greet()

# printing a "x" number "n" times using parametric recurssion
def pri(x,n):
    if n == 0:
        return
    print(x)
    pri(x,n-1)
# pri(10,3)


# print i to n number using recurssion
def i_to_n(i,n):
    print(i)
    if i == n:
        return
    i_to_n(i+1,n)

# i_to_n(5,10)

# print i to n number using recurssion
def one_to_n(n,i=1):
    print(i)
    if i == n:
        return
    one_to_n(n,i+1)

# one_to_n(10)

# print 1 to n using tail recurssion or backtracking
def tail_one_to_n(n):
    if n == 0:
        return
    tail_one_to_n(n-1)
    print(n)

# tail_one_to_n(50)

# sum of n natural numbers
def  rec_sum(s,i,n):
    if i>n:
        print(s)
        return
    rec_sum(s+i,i+1,n)
# rec_sum(0,1,5)

# functional recurssion -->> here we don't print we return something
# sum of  n natural numbers
def rec_sum_1(n):
    if n == 0:
        return 0
    return n+rec_sum_1(n-1)

# print(rec_sum_1(5))

# sum of elements of list
def rec_sum_l(l):
    if len(l) == 0:
        return 0
    return l.pop() + rec_sum_l(l)

# print(rec_sum_l([1,2,3,4,5]))


# factorial of a number
def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)

# print(factorial(6))


# # reverse an array using recurssion

n_l=[]
def rec_arr_rev(l):
    if len(l) == 0:
        return n_l
    n_l.append(l.pop())
    return rec_arr_rev(l)
l=[1,2,3,4]
# print(rec_arr_rev(l))

# given a array and have to reverse the array based on the index provided

def arr_rev(s,e,l):
    if (s > e):
        return l
    l[s] , l[e] = l[e] , l[s]
    return arr_rev(s+1,e-1,l)

# print(arr_rev(0,7,[5,7,3,2,6,1,5,9]))

# chech weather a string is a palindrome or not using loop
st1="srs1"
l1=list(map(str,st1))
s=0
e=len(st1) - 1
while s<=e:
    l1[s] , l1[e] = l1[e] , l1[s]
    s,e=s+1,e-1
st2="".join(l1)
# print(st2 == st1)

# optimized soln (time complexity -->> o(n))
st1="srs"
s=0
e=len(st1) - 1
while s<=e:
    if st1[s] != st1[e]:
        print(False)
        break
    s,e=s+1,e-1
# else:
#     print(True)

# chech weather a string is a palindrome or not using loop(brute force method) (time complexity -->> o(n^2))
def str_palindrome(s,e,st):
    l=list(st)
    if s>=e:    
        return st
    l[s],l[e] = l[e],l[s]
    st="".join(l)
    return str_palindrome(s+1,e-1,st)

# print(str_palindrome(0,2,"mom") == "mom")

# optimized soln (time complexity -->> o(n))
def str_palindrome1(s,e,st):
    if st[s]!=st[e]:    
        return False
    return str_palindrome(s+1,e-1,st)

# print(str_palindrome1(0,4,"mom12") == "mom12")


# fibonacci series
# number at nth position in fibonacci sequence
def fibonacci(n):
    if n==0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

# print(fibonacci(9))

    
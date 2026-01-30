# ************Exception handling (Try and except)*********
# this is used to handle errors

a="code"# taking input
print(f"Multiplication table of {a}:") # printing the statement
# what if the input is a string literal like krishna then it will cause a error to handle this we are using try and except method
try: # first try the below codee with given input if possible then print the table if not possible then skip this and goto excepr part
    for i in range(1,11):# using for loop to print the table
        print(f"{int(a)} x {i} = {i*int(a)}")
except IndexError: # if the error is Indexerror then print the following
    print("Invalid input")
except AttributeError: # if the error is Attributeerror then print the following
    print("enter valid input")
except TypeError: # if the error is Typeerror then print the following
    print("Enter valid type of data")
except ValueError: # if the error is Valueerror then print the following
    print("Enter correct value")
except NameError: # if the error is Nameerror then print the following
    print("Sorry an unknown error")

# the could will not stop because of the invalid input or some error above


# finally clause -> it will exicute irrespectiive of try/excute
a="kh"
try:
    if a%2==0:
        print(f"{a} is even")
    else:
        print(f"{a} is odd")
except:
    print("Enter valid value")
finally: # this will exicute weather the above try and except exicuted or not
    print("code is completed")

# finally clause in function
def e_o(n):
    try:
        if n%2==0:
            print(f"{n} is even")
        else:
            print(f"{n} is odd")
        return 1
    except:
        print("Enter valid value")
        return 0
    finally: # this will exicute weather the above try and except exicuted or not
        print("code is completed")
x=e_o(5) # by  this argument the output should be nis odd and return 1 after returning the function should get stop but finally was exicuted
print(x)
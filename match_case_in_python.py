# match case in python is just like switch case in c but you can't use break statement here
x=24
match x:
    case 0:
        print(x,"x is zero")
    case _ if x>0: # this a default  case
        print(x,"is positive")
    case _ if x<0: # this a default  case
        print(x,"is negative")
    case _:
        print(x,"is not a number")
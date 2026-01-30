# **********raise keyword********
# raising custome errror
a=input("Enter value between 2 and 9: ")
if a!="quit":
    if a<2 or a>9:
        raise ValueError("value should be between 2 and 9") # this will raise valueerror and stop execution of code furtherquit

# you can raise any error you want
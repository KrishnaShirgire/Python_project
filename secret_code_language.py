n=int(input("Enter '1' if you want to convert the text into code otherwise enter 2 to convert code into text:"))
if n==1:
    txt=input("Enter text:")
    list1=txt.split(" ")
    for el in list1:
        if len(el)<3:
            for i in range(len(el)):
                print(el[len(el)-(i+1)],end="")
            print(end=" ")
        else:
            k=list(el)
            l=k.pop(0)
            k.append(l)
            k.append("hjk")
            print("khj",end="")
            for i in k:
                print(i,end="")
            print(end=" ")
else:
    code=input("Enter code:")
    list2=code.split(" ")
    for el in list2:
        if len(el)<3:
            for i in range(len(el)):
                print(el[len(el)-(i+1)],end="")
            print(end=" ")
        else:
            k=list(el)
            del k[0:3]
            del k[-3:len(k)]
            l=k.pop(-1)
            print(l,end="")
            for i in k:
                print(i,end="")
            print(end=" ")
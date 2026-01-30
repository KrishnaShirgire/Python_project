# maths test
que=["what is answer of 2*2","what is answer of 2**6","what is 5!","what is 6!"]
ans=[4,64,120,720]
k=0
r=0
for i in que:
    print(i)
    a=int(input("Enter answer:"))
    if a==ans[k]:
        print("Your answer is correct")
        print("You won:",10*(k+1),"rupees")
        r=r+10*(k+1)
    else:
        print("Soory!,your entered wrong answer")
    k+=1
print("congradulations you won",r,"rupees")
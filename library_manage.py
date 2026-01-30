# *****LIBRARY MANAGEMENT SYSTEM*****
class library:
    def __init__(self,books):
        self.books=books
    
    @property
    def count(self):
        c=0
        for i in self.books:
            c+=1
        return c

books=[]
l1=library(books)
while True:
    n=int(input("Enter 1 to look books\nEnter 2 to add books\nEnter 3  to look number of books\nEnter 4 to remove a book\nEnter 5 to exit:\n"))
    if n==5:
        break
    elif n==1:
        print("The books are:",l1.books)
    elif n==2:
        b=input("Enter the book:")
        books.append(b)
        library(books)
        print("Book added successfully")
    elif n==3:
        print("The number of books:",l1.count)
    else:
        b=input("Enter the book:")
        l1.books.remove(b)
        library(books)
        print("book removed successfully")
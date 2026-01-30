# ***********FILE I/O ***********
# here we do perations on file like to read,write,append,update,delete data in the file
# to do all these operations we have to open the file -> open("filename.txt".,"mode")
# you have to specify that in which mode you are openaning ,text(t) or binary(b) and default is text

# *******MODES*********
# 1. r -> file open in read mode if file not exist gives a error, this is default mode i.e. if no mode is passed then r will be consider
# 2. w -> open file in write mode and also delete all the pre-existing data in the file, if file not exist then create a file
# 3. a -> open file in append mode, if file does not exist then create a new file
# 4. x -> create a new file if pre-exists then throw an error

# 1. open("filename","mode") -> open file in specfied mode in the variable
f=open("practice.txt","r") # practice.txt file is opened in read mode

# 2. read(el) -> return all data from the file , tou can read number of elements too by mentioning it in bracks defaut=read all file
c_in_f=f.read() # all content of the file copied in the c_in_f variable
print(c_in_f)

# 3. close() -> close the file
f.close() # practice.txt file closed

# openaning file in write mode -> clear pre-existing data and add new data
f=open("practice2.txt","w")
f.write("hello, welcome to the new file")
f.close()

f=open("practice2.txt","r")
text=f.read()
print(text)
f.close()

# opening file in append mode -> add data at the end of file
f=open("practice3.txt","a")
f.write("hi, these is the third file")
f.close()

# opening file using "WITH" keyword -> here the file automatically get closed

with open("practice2.txt","at") as f:
    f.write("\nOpening file with 'with' keyword")

# reading a file line by line using readline() function
f=open("practice2.txt","r")
while True:
    line=f.readline()
    if not line:
        break
    print(line)

# Writing in a file using writeline() method
f=open("practice3.txt","w")
names=["krishna\n","viraj\n","siddhant"]
f.writelines(names)
f.close()

# seek(num) -> move the cursor to num+1 th position from his exsisting position
# tell() -> tell where the cursor is
with open("practice2.txt","r") as f:
    f.seek(10) # move cursor to 11th character
    text=f.read(5) # read the 5 character from 11th character
    print(text)
    cursor=f.tell()
    print(cursor)

# truncate(num) -> keep the num number of element and delete the remaining elements
with open("practice.txt","w") as f:
    f.write("Hello World")
    f.truncate(5)

with open("practice.txt","r") as f:
    print(f.read())
    
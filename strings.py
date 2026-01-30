# **********STRINGS**********
name="Krishna"
# multi-line string must written in Triple double/single quote
sentence="""HEY
I AM KRISHNA
I AM FINE
I HOPE YOU'R FINE TOO"""
surname="shirgire"
print(sentence)
print("Hello",name+surname) # string concatenation

# indexing starts from 0 to n-1 here n is length of string
print(name[0]) # accessing character of a string by indexing
print(name[1])
print(name[2])

print(len(sentence)) # gives length(no. of characters) of string sentence
# length calculation can be done by using for loop
count=0
for character in name:
    print(character)
    count+=1
print(count)

# ******string slicing*****[start:end:increment]->start(included,default=0,optional),end(exluded,default is last character,optional),increment(default=1,optional)
print(name[1:5]) # print the charcter at inedex 1,2,3,4 but not at 5 it excludes
print(name[1:5:2]) # print the character at index 1,3 because leaves the 2 spaces between

print(name[-1]) # this is called negative indexing prints the last character of string named name->start from last chacter and comes to forst
print(name[-4:-1]) # slicing can be done negatively too now prints the character between -4(including) to -1(excluding)

#**********STRING METHODS*********
# you can change inplace in string ex:-a[0]="n"->is not possible  they are immutable
a="krishna"
b=a.upper() # convert all letter of string in upper case[upper()] and create a new string does not chane the original one
print(b)
b=b.lower() # convert all letter of string in lower case[lower()] and create a new string does not chane the original one
print(b)
b=b.capitalize() # convert first letter of string in uppercase and all other to lowercase [capitalize()] and create a new string does not chane the original one
print(b)
b=b.replace("Krishna","shirgire") # replace old all character/word with new replace(old,new) and create a new string does not chane the original one
print(b)
b=b.split() # split method convert a string and create a list at instance which provided in paranthesis
print(b)
k="hi krishna hi"
print(k.count("hi")) # count the ocuurance of the substring or letter
print(k.endswith("hi")) # check weather the string is ending with hi or not and return true or false
print(k.find("krishna")) # check the first occurance of substring in string if present return the starting index if not return negative number
# alphanumeric->meaning is a string formed from A-Z or a-z or 0-9
q="welcometovscode"
print(q.isalnum()) # check weather a string is alpha numeric or not and reutrn boolean accordingly
# alpha->if string is made up of only alphabets
print(q.isalpha()) # check weather a string is alpha or not
print(q.islower()) # check all character is in lower case or not
print(q.isupper()) # check all character is in uppere or not
p="heywelcome\n"
print(p.isprintable()) # return true if all character are printavle and return false if not (\n is not printable)
print(p.isspace()) # return true if space present or false
print(p.startswith("h")) # return true if string starts with h otherwise false
print(p.swapcase()) # convert all lower case to upper and vice-versa
n="Hi krishna"
print(n.title()) # convert first letter of every word to uppercase in the string


# ***STRING FORMATTING*********

string="Hey my name is {} I am from {}"
name="krishna"
country="India"
print(string.format(name,country)) # old method name goes to first curly braces and country goes to second curly braces
print(f"Hey my name is {name} I am from {country}") # new method of f-string
price=89.67538
print(f"One doller is = {price:.2f} rupees")

# **********Doc string*****
# are string literals that appear right above the function defination, class,module
def square(n):
    '''takes a number input,return the square of that number'''#this is a docstring should be written right after the function name
    return n*n

print(square(5))
print(square.__doc__) # this is a syntax to know the docstring of a function or class if there is no docstring then return none
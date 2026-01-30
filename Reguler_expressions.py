import re # this is build in package to use regular expression

# Meta characters
# 1. [] -> represents a character class (capital(A_Z)) only and matches any of present
# 2. ^ -> matches the beganing
# 3. $ -> matches the end
# 4. . -> match every character except new line character
# 5. ? -> matches zero or non occurrance
# 6. | -> means or (matches any of the character)
# 7. * -> any number of occurance including 0 number of occurance
# 8. + -> one or more occurance
# 9. {} -> maatches a specific number of occurance of preceding expressions
# 10. \ -> escape special characters

pattern="Cloaning"
text="I was a Cloaning a list and Dloaning a list"

match = re.search(pattern,text) # return the first pattern exists in the text or not
print(match)

pattern1=r"[A-Z]"+"loaning"
n_match=re.findall(pattern1,text) # returns the matched pattern in text as a list
print(n_match)


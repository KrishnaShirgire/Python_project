# ************DICTIONARIES********
# ordered collection of data in the form of key:value pair,mutable
dict1={} # empty dictionary
print(dict1)
dict2={
    "name":"krishna",
    "roll no":70,
    "pi":3.14
}
print(dict2)

# accesing dictionary value by key if key not exist then throw an error
print(dict2["name"])

# accessing dictionary by get function if key not exist then return none
print(dict2.get("name"))

# accessing dictionary keys by for loop
for keys in dict2.keys():
    print(keys)

# accesseing dictionary values by for loop
for value in dict2.values():
    print(value)

# accessing all values of dictionary by their keys using for loop
for key in dict2.keys():
    print(dict2[key])

# accessing by for loop in different form(string formatting)
for key,value in dict2.items():
    print(f"the value associate with the {key} is {value}")

# dictionary methods
# 1.items() -> return all key:value pair in the dictionary
print(dict2.items())

# 2. keys() -> return all keys in the dictionary
print(dict2.keys())

# 3.values() -> return all values in the dictionary
print(dict2.values())

# 4. get() -> return value of that key if key not exist then return none
print(dict2.get("roll no"))

dict3={
    "age":20,
    "cgpa":8.4
}

# 5. update() -> update the whole other dictionary to first
dict2.update(dict3)
print(dict2)

# 6. clear() -> clear all the items in the dictionary 
dict3.clear()
print(dict3)

# 7. pop() -> remove the key value pair(key must be entered)
dict2.pop("cgpa")
print(dict2)

# 8. popitem() -> remove the last key:value pair of the dictionary and also return the removed item
s=dict2.popitem()
print(dict2)
print(s)

# 9. "del" keyword delete the dictionary if no key is passed in del keyword
del dict3
del dict2["pi"]
print(dict2)
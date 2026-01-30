# *********SETS************
# unorderd collection of data immutable,not contaim duplicate values
s1=set() # empty set
print(s1)
print(type(s1))
s2={4,5,3,"code",3.14,True} # dont take repeated data
print(s2)

# accessing element of set using for loop
for value in s2:
    print(value)

# to check weather element "in" the set exist or not use in and "not in" keyword

# set methods
# 1. union() -> return the union of two set
set1={1,2,3,4,5}
set2={3,4,5,6,7}
print(set1.union(set2))

# 2. intersection() -> return th intersection of two sets
print(set1.intersection(set2))

# 3.update() ->  update set1 with value  of set2
set1.update(set2)
print(set1)

# 4.intersection_update() -> common ele of both set were replaced in set1
set1.intersection_update(set2)
print(set1)

# 5.symmetric_difference() -> return all ele which are not common in both the set
set1={1,2,3,4,5}
print(set1.symmetric_difference(set2))

# 6. symmetric_difference_update() -> update set1 with the values which are not common in both the set
set1.symmetric_difference_update(set2)
print(set1)

# 7. difference() -> return the difference of set1 with set2
set1={1,2,3,4,5}
print(set1.difference(set2))

# 8. difference_update() -> update set1 with the difference of set1 and set2
set1.difference_update(set2)
print(set1)

# 9. isdisjoint() -> check weather two sets are totally different are not(no common element) return true if disjoint otherwise false
print(set1.isdisjoint(set2))

# 10. issuperset() -> check weather set1 is superset of set2 or not if yes then return true otherwise false
print(set1.issuperset(set2))

# 11. issubset() -> check weather set1 is subset of set2 or not if yes then return true otherwise false
print(set1.issubset(set2))

# 12. add() -> add element to set
set1.add(6)
print(set1)

# 13. remove() -> remove elemnet from the set if element not present then shows keyerror
set1.remove(6)
print(set1)

# 14. discard() -> remove the element from set if element not present then no error will occur
set1.discard(2)
print(set1)

# 15. pop() -> remove the any element from set and return the element
set1={1,2,3,4,5}
k=set1.pop()
print(k)

# 16. clear() -> delete all the element from the set
set1.clear()
print(set1)

# 17. "del" keyword delete the entire set
del set1


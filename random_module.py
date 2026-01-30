# *******RANDOM MODULE********
# random module is used to choose random element from list,random number from a range or etc..
# to do all this thing you have to import random module
import random

# 1. randint(start,end) -> choose the number beween startr and end both inclusive
r_n=random.randint(1,10)
print(r_n)

# 2. random() -> choose the random float between 0 to 1
r_f=random.random()
print(f"{r_f:.2f}")

# 3. uniform(a,b) -> choose a float between a to b
r_f=random.uniform(1,10)
print(r_f)

# 4. choice(list) -> choose a random element in the list
l=[1,2,3,4,5,6]
r_e=random.choice(l)
print(r_e)

# 5. sample(list,num) -> choose the num numbers from the list
n_l=random.sample(l,2)
print(n_l) 

# 6. shuffle(list) -> shuffle the list
random.shuffle(l)
print(l)


# *****clear and clutter********
import os
r="Users\Asus\Documents\prime\prime1"
for i in range(1,6):
    r=r+str(i+30)
    t="\\"+r
    os.mkdir(t)
    os.rename(t,"i.png")
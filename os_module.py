# ************OS MODULE **************
# os module is a big module which deals with the operating system and folders,files,directories,etc.

import os
# 1. os.name -> returns the file name and the operating system (nt==windows) (run)
print(os.name)

# 2. os.getcwd() -> return the current working directory (run)
print(os.getcwd())

# 3. os.mkdir(path) -> create a new file (run)
r=r"\Users\Asus\Documents\prime\prime2" # path of the file 
# print(os.mkdir(r))

# 4. os.chdir(path) -> change directory  to the new path (run)
os.chdir(r)

# 5. os.listdir(path) -> return the list of ll directory in the path (run)
print(os.listdir(r))

# 6. os.remove(path) -> remove the file at specific path
t=r"\Users\Asus\Pictures\Screenshots"
# os.remove(t)

# 7. os.rmdir(path) -> remove the empty dictionaries at specified path

# 8. os.rename("old name.txt","new name.txt") -> rename the file (run)
# s=r"C:\Users\Asus\Documents\python_venv\virtual_env"
# os.rename(s,"preactice2.txt")

# 9. os.path.exists(path) -> check weather path exists or not (run)
print(os.path.exists(t))

# 10. os.path.isdir(path) -> check specified path is directory or not (run)
print(os.path.isdir(t))

# 11. os.path.isfile() -> check specified path is file or not (run)
print(os.path.isfile(t))

# 12. os.system(command) -> runs specific command
os.system("ls")

# 13. os.urandom(num) -> Returns a string of size random bytes suitable for cryptographic use.
print(os.urandom(16))


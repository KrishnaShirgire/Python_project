#*********Threding module********
# multithreading -> is a process supperts to run mutiple function at the same time
import threading
import time
import multiprocessing
def fun(seconds):
    print(f"sleeping for {seconds} seconds")
    time.sleep(seconds)

# normal function call -> call one after other
start=time.perf_counter()
fun(4)
fun(3)
fun(2)
end=time.perf_counter()

print(f"Time required to exicute functions by noormal function call:{end-start}")

# calling by mutithreading
start=time.perf_counter()
t1=threading.Thread(target=fun,args=[4])
t2=threading.Thread(target=fun,args=[3])
t3=threading.Thread(target=fun,args=[2])
end=time.perf_counter()

start=time.perf_counter()
t1.start() # start execution of function and move forward and let the function be in process
t2.start() # start execution of function and move forward and let the function be in process
t3.start() # start execution of function and move forward and let the function be in process

# these three join start simulteneously so time count will be least
t1.join() # wait till the t1 ends
t1.join() # wait till the t2 ends
t1.join() # wait till the t3 ends

end=time.perf_counter()

print(f"Time required to exicute functions by multi threading:{end-start}")

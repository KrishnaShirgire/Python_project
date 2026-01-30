# ********TIME MODULE*********
import time

t=time.time() # return the number of seconds completed till now when the time() created

print("I am started")
time.sleep(1) # It holds for 2 seconds and next program will run after 2 sec
print("I am ended")

t=time.localtime() # return the current local time
print(t)
print(t.tm_year) # return the year
print(t.tm_mon) # return the month(jan=1,dec=12)
print(t.tm_mday) # return the date
print(t.tm_hour) # return the hour(0 to 24)
print(t.tm_min) # return the min
print(t.tm_sec) # return the sec
print(t.tm_wday) # return the day(mon=0,sun=6)

current_time=time.strftime("%Y-%m-%d %H:%M:%S",t)  # convert local time in format we specified
print(current_time)

print(time.gmtime()) # return universal time

# by the following we get the time required to complete the for loop
# start=time.perf_counter()
# for i in range(10000):
#     print(i)
# end=time.perf_counter()
# print(f"time required to run for loop {end-start}")

# time.zone -> return the difference between local time zone an utc time zone
# print(time.Zone)

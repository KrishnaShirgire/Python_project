import time
c_time=time.strftime("%H:%M:%S") # give current time [strftime()]
print(c_time)
h_time=time.strftime("%H") # give current hour
print(h_time)
m_time=time.strftime("%M") # give current minute
print(m_time)
s_time=time.strftime("%S") # give current second
print(s_time)

if h_time<="11" and m_time<="59" and s_time<="59":
    print("Good Morning Sir")
elif h_time>"11" and m_time<="59" and s_time<="59" and h_time<="16" and m_time<="59" and s_time<="59":
    print("Good afternoon Sir")
elif h_time>"16" and m_time<="59" and s_time<="59" and h_time<="20" and m_time<="59" and s_time<="59":
    print("Good Evening Sir")
else:
    print("Good night Sir")
# program to find execution time for functions

import time
import timeit

# ---- using simple loop method ----

def sum_fun():
    s = 0
    for i in range(1,100001):
        s = s + i
    return s

def check_time(fun_list):
    for f in fun_list:
        st = time.time()
        f()
        et = time.time()
        print("time taken by", f.__name__, "is", round(et-st,6),"sec")

flist = []
flist.append(sum_fun)

check_time(flist)

# note: time may change every run coz cpu load etc


# ---- using decorator ----

def time_dec(func):
    def wrap(*a, **b):
        s = time.time()
        res = func(*a, **b)
        e = time.time()
        print("time taken by", func.__name__, "is", round(e-s,6),"sec")
        return res
    return wrap

@time_dec
def add(a,b):
    c = a+b
    return c

print("result:",add(10,20))


# ---- using timeit ----

def sum_fun2():
    s = 0
    for i in range(1,100001):
        s = s + i
    return s

def timeit_check(flist):
    for f in flist:
        t = timeit.timeit(f, number=10)
        print("avg time for", f.__name__, ":", round(t,6),"sec")

f2 = []
f2.append(sum_fun2)

timeit_check(f2)

# we can add many functions (like 100) in list and get time easily

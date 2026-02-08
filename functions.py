#function
def add(a,b):
    return a + b

result = add(10,3)
print(result)

#*******#
def greet(name):
    return f"Hi {name}"

result = greet("Tarun")
print(result)
    
#default argument
def greet_1(name, city="Hyderabad"):
    return f"Hi {name} from {city}"

result = greet_1("Tarun", "bangalore")
print(result)

#*args
def total(*args):
    s = 0
    for n in args:
        s += n
    return s

result = total(1,2,3,4,5)
print(result)

#kwargs
def print_user(**kwargs):
    for k,v in kwargs.items():
        print(k,v)
    
print_user(id = 1, name="Tarun", role = "DE")

#Function with return value
def get_user():
    return 1, "Tarun", True

uid, name, active = get_user()
print(get_user())

def add_items(lst):
    lst.append(10)

nums = [1, 2]
add_items(nums)
print(nums)

#Global
x = 10

def show():
    print(x)

show()

#Local
def show():
    y = 20
    print(y)

show()

#make inner variable global
i = 40

def add():
    global i
    i = i + 10
    print(i)

add()
print(i)

#Enclosing

def outer():
    a = 5
    def inner():
        print(a)
    inner()

outer()

#enclosing with nonlocal
def outer():
    a = 5
    def inner():
        nonlocal a
        a = a + 1
        print(a)
    inner()

outer()

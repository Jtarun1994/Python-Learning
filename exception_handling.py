#Basic Try/Except
print("**Basic Try/Except**")

try:
    x = int("abc")
except ValueError:
    print("Value Conversion Error")

#Multiple except block
print("**Multiple except block**")

try:
    a = int("10")
    b = 10/0
except ValueError:
    print("Conversion failed")
except ZeroDivisionError:
    print("Division with zero Error")

#Generic Exception
print("***Generic Exception****")

try:
    lst = [1,2]
    print(lst[5])
except Exception as e:
    print("Error Occured", type(e).__name__)


#Else Block
print("Else Block")

try:
    num = int("10")
except ValueError:
    print("conversion error")
else:
    print("Success", num)
    print(type(num))

#Finally Block
print("***FInally Block**")

try:
    print("Inside Try")
    1/0
except ZeroDivisionError:
    print("Handled Error")
finally:
    print("This always run")

#Nested Try/Except
print("****Nested Try****")

try: 
    try:
        x = int("abc")
    except ValueError:
        print("Inner handled ValueError")
        raise
except Exception:
    print("Outer Exception")

#Raising Exception
print("***Raising Exception**")

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount

print(withdraw(1000, 500))
#print(withdraw(1000, 2000))

#Custom Exception
print("***Custom exceptions***")

class InvalidAgeError(Exception):
    pass

def vote(age):
    if age < 18:
        raise InvalidAgeError("Age must be greater than 18")
    return "Eligible"


#print(vote(13))
print(vote(20))

#Exception + Function
print("***Exception + Function***")

def safe_divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return None
    

print(safe_divide(10, 2))
print(safe_divide(10, 0))
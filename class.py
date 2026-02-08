#sample Class
print("Sample Class")

class person:
    pass

p1 = person()
p2 = person()

print(p1)
print(p2)

#Add Attritubes to object

p1 = person()
p1.name = "Tarun"
p1.age = 30

p2 = person()
p2.name = "Ravi"
p2.age = "25"

print(p1.name, p1.age)
print(p2.name, p2.age)

#Self
print("---SELF----")

class person:
    def show(self):
        print("Hello")

p = person()
p.show()      #p.show() --> person.show(p)

#init
print("---------INIT--------")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Tarunj", 30)
p2 = Person("Ravit", 25)

print(p1.name, p1.age)
print(p2.name, p2.age)

#Method Works on Object data
print("---Method works on object data---")

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello", self.name)

p = Person("Tarun")
p.greet()

#Class Variable and Instance Variable
print("----Class Variable vs Instance Variable-----")

class Employees:
    company = "XYZ"

    def __init__(self, name):
        self.name = name

e1 = Employees("A")
e2 = Employees("B")

print(e1.company, e1.name)
print(e2.company, e2.name)

#BankAccount
print("-------BankAccount---------")

class BankAccount:
    def __init__ (self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance")
        else:
            self.balance -= amount

    def show_balance(self):
        print("Balance", self.balance)

acc = BankAccount(1000)
acc.show_balance()
acc.deposit(500)
acc.show_balance()
acc.withdraw(900)
acc.show_balance()
acc.withdraw(1800)
acc.show_balance()

#Inheritance
("---Inheritance----")

class Animal:
    def sound(self):
        print("Animal Sound")

class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

d = Dog()
c = Cat()

d.sound()
c.sound()

#Super
print("----Super-----")

class Parent:
    def show(Self):
        print("Parent")

class Child(Parent):
    def show(self):
        super().show()
        print("Child")

p = Child()
p.show()

#Polymorphism
print("-----Polymorphism-------")

class Dog:
    def speak(self): print("Bark")

class Cat:
    def speak(self): print("Meow")

def make_sound(animal):
    animal.speak()

make_sound(Dog())
make_sound(Cat())

#Composition
print("----Composition----")

class Engine:
    def start(self):
        print("Engine Started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car Moving")

c = Car()
c.drive()

#Encapsulation
print("-----Encapsulation--------")

class Account:
    def __init__(self):
        self.__balance = 0

    def deposite(self, amt):
        self.__balance += amt 

    def show(self):
        print(self.__balance)

acc = Account()
acc.deposite(500)
acc.show()

#Magic Methods
print("---Magic Methods----")

class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name
    
p = Person("Tarun")
print(p)

#Iteration using class
print("---Iteration using class----")

class Count:
    def __init__(self, max):
        self.max = max
        self.current = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.max:
            raise StopIteration
        self.current += 1
        return self.current
    
c = Count(5)

for i in c:
    print(i)

print("-----------------------------------------")
class Logger:
    def log(self,msg):
        print("LOG:", msg)

class Service:
    def __init__(self, logger):
        self.logger = Logger()

    def run(self):
        self.logger.log("Service Running")

l = Logger()
l.log("Hello")
s = Service(Logger())
s.run()
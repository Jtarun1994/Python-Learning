#Immutable
print("Immutable")
a = 10
b = a
print("a:", a, id(a))
print("b:", b, id(b))

a = a + 1
print("a: new", a, id(a))
print("b: same", b, id(b))

print("-"*30)

#Mutable
print("Mutable")

x = [1,2]
y = x

print("x:", x, id(x))
print("y:", y, id(y))

x.append(3)
print("x:after", x, id(x))
print("y:after", y, id(y))

print("-"*30)

#is vs ==
p = [1,2]
q = [1,2]
r = p

print(p == q)
print(q == r)
print(p == r)
print(p is r)
print(q is r)

print("p:", p, id(p))
print("q:", q, id(q))
print("r:", r, id(r))

print("-"*30)


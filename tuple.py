t = (1,2,3)
print(t)

t1 = (1,)
print(t1)

print(isinstance(t1, tuple))

t2 = 1,2,3
print(isinstance(t2, tuple))
print(type(t2))

t3 = (1,[2,3])
t3[1].append(4)
print(t3)

a,b,c = t
print(a,b,c)

t4 = (1,2,3,3)
print(t4.count(2))

print(t4.index(2))

t5 = (4, 3, 6, 1)
print(t5)

t6 = [4, 3, 6, 1]
print(t6)
s = {1,2,3}

print(s)
print(type(s))
print(isinstance(s, set))

s.add(3)
print(s)

s1 = {1,(3,1)}
print(s1)

s.add(4)
print(s)

s.remove(3)
print(s)

s.discard(10)
print(s)

s.discard(2)
print(s)

s4 = {1,3,6,2,7,8}
s4.pop()
print(s4)
s4.pop()
print(s4)

s4.clear()
print(s4)

se1 = {1,2,4,5}
se2 = {1,3,5,7}

#union
se3 = se1 | se2
print(se3)

#intersection
se4 = se1 & se2
print(se4)

#difference
se5 = se1 - se2
print(se5)

#symmetric difference
se6 = se1 ^ se2
print(se6)

x = {1,2}
x.update([3,4])
print(x)

a = {1,2,3}
b = {3,4}

a.intersection_update(b)
print(a)

a.difference_update(b)
print(a)

a.symmetric_difference_update(b)
print(a)

print(a.issubset(b))
print(b.issuperset(a))

